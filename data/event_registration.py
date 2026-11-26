"""
Lagos Tech Week - Event Registration System (functions only)
"""

import csv

FIELDNAMES = ["name", "email", "phone", "ticket_type"]


# ---------------------------------------------------------------
# PHASE 1: ATTENDEE AND SESSION HELPERS (replace the two classes)
# ---------------------------------------------------------------
# An attendee is a dictionary:
#   {"name": ..., "email": ..., "phone": ..., "ticket_type": ...}
# A session is a dictionary:
#   {"title": ..., "speaker": ..., "capacity": ..., "attendees": [emails]}

def make_attendee(name, email, phone, ticket_type):
    return {
        "name": name,
        "email": email,
        "phone": phone,
        "ticket_type": ticket_type,
    }


def attendee_to_string(attendee):
    # "\u2014" is the long dash from the brief.
    return f"{attendee['name']} ({attendee['email']}) \u2014 {attendee['ticket_type']}"


def make_session(title, speaker, capacity):
    # A fresh empty list is created each time this function runs,
    # so every session gets its OWN list of attendees.
    return {
        "title": title,
        "speaker": speaker,
        "capacity": capacity,
        "attendees": [],
    }


def session_to_string(session):
    taken = len(session["attendees"])
    return f"{session['title']} by {session['speaker']} \u2014 {taken}/{session['capacity']} seats taken"


def session_is_full(session):
    return len(session["attendees"]) >= session["capacity"]


def session_available_seats(session):
    return session["capacity"] - len(session["attendees"])


def add_attendee_to_session(session, attendee):
    # Check 1: is there room?
    if session_is_full(session):
        print(f"Sorry, '{session['title']}' is full.")
        return False
    # Check 2: already signed up?
    if attendee["email"] in session["attendees"]:
        print(f"{attendee['name']} is already signed up for '{session['title']}'.")
        return False
    session["attendees"].append(attendee["email"])
    return True


def remove_attendee_from_session(session, email):
    if email in session["attendees"]:
        session["attendees"].remove(email)
        return True
    return False


# ---------------------------------------------------------------
# PHASE 2: REGISTRATION FUNCTIONS
# ---------------------------------------------------------------

def register_attendee(attendees):
    name = input("Full name: ").strip()
    # Lowercase + strip so Amara@Email.com and amara@email.com match.
    email = input("Email: ").strip().lower()

    if not name or not email:
        print("Name and email cannot be empty.")
        return

    if email in attendees:
        print("That email is already registered.")
        return

    phone = input("Phone: ").strip()

    # Keep asking until the ticket type is valid.
    while True:
        ticket = input("Ticket type (Regular/VIP): ").strip().lower()
        if ticket == "regular":
            ticket_type = "Regular"
            break
        elif ticket == "vip":
            ticket_type = "VIP"
            break
        else:
            print("Please type Regular or VIP.")

    attendees[email] = make_attendee(name, email, phone, ticket_type)
    print(f"Registered: {attendee_to_string(attendees[email])}")


def sign_up_for_session(attendees, sessions):
    email = input("Attendee email: ").strip().lower()
    if email not in attendees:
        print("No attendee with that email. Register them first.")
        return

    print("Available sessions:")
    for title in sessions:
        print(f"  - {title}")

    title_input = input("Session title: ").strip()

    # Case-insensitive match, so "intro to ai" still finds "Intro to AI".
    chosen = None
    for title in sessions:
        if title.lower() == title_input.lower():
            chosen = title
            break

    if chosen is None:
        print("Session not found.")
        return

    if add_attendee_to_session(sessions[chosen], attendees[email]):
        print(f"Signed up for '{chosen}'.")


def search_attendee(attendees, query):
    query = query.lower()
    matches = []
    for a in attendees.values():
        # "in" gives us a partial match.
        if query in a["name"].lower() or query in a["email"].lower():
            matches.append(a)
    return matches


def find_attendee_sessions(sessions, email):
    found = []
    for title, session in sessions.items():
        if email in session["attendees"]:
            found.append(title)
    return found


# ---------------------------------------------------------------
# PHASE 3: PERSISTENCE, REPORT & MENU
# ---------------------------------------------------------------

def save_attendees(attendees, filename="attendees.csv"):
    # newline="" stops blank lines appearing between rows on Windows.
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for a in attendees.values():
            writer.writerow(a)  # each attendee is already a dictionary


def load_attendees(filename="attendees.csv"):
    attendees = {}
    try:
        with open(filename, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                attendees[row["email"]] = make_attendee(
                    row["name"], row["email"], row["phone"], row["ticket_type"]
                )
    except FileNotFoundError:
        # First ever run: no file yet, so start empty.
        return {}
    return attendees


def event_summary(sessions, attendees):
    print("\n===== LAGOS TECH WEEK SUMMARY =====")
    total_signups = 0
    for session in sessions.values():
        taken = len(session["attendees"])
        total_signups += taken
        line = f"{session['title']} | {session['speaker']} | {taken}/{session['capacity']} seats"
        if session_is_full(session):
            line += " [FULL]"
        print(line)

    vip_count = 0
    for a in attendees.values():
        if a["ticket_type"] == "VIP":
            vip_count += 1

    print("-----------------------------------")
    print(f"Total registered attendees: {len(attendees)}")
    print(f"Total session sign-ups: {total_signups}")
    print(f"VIP attendees: {vip_count}")


def print_menu():
    print("\n--- Lagos Tech Week ---")
    print("1) Register Attendee")
    print("2) Sign Up for Session")
    print("3) Search Attendee")
    print("4) Event Summary")
    print("5) Save & Exit")


def main():
    # At least 3 sessions, different speakers and capacities.
    sessions = {
        "Intro to AI": make_session("Intro to AI", "Dr. Bello", 30),
        "Fintech in Africa": make_session("Fintech in Africa", "Ngozi Eze", 20),
        "Building with Python": make_session("Building with Python", "Tunde Adeyemi", 2),
    }

    attendees = load_attendees()

    while True:
        print_menu()
        try:
            choice = input("Choose an option (1-5): ").strip()

            if choice == "1":
                register_attendee(attendees)

            elif choice == "2":
                sign_up_for_session(attendees, sessions)

            elif choice == "3":
                query = input("Search by name or email: ").strip()
                results = search_attendee(attendees, query)
                if not results:
                    print("No matches found.")
                for a in results:
                    print(attendee_to_string(a))
                    booked = find_attendee_sessions(sessions, a["email"])
                    print("   Sessions:", ", ".join(booked) if booked else "none yet")

            elif choice == "4":
                event_summary(sessions, attendees)

            elif choice == "5":
                save_attendees(attendees)
                print("Saved. See you at Landmark Centre!")
                break

            else:
                print("Please choose a number from 1 to 5.")

        except (EOFError, KeyboardInterrupt):
            # Ctrl+C or Ctrl+D: save so no work is lost, then leave.
            save_attendees(attendees)
            print("\nSaved and exiting.")
            break
        except Exception as e:
            # Last safety net so bad input never crashes the program.
            print(f"Something went wrong: {e}")


if __name__ == "__main__":
    main()