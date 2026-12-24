import utils
import math
import datetime


def classify_bmi(bmi: float): #convert bmi value to float
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25.0:
        return "Normal weight"
    if bmi < 30.0:
        return "Overweight"
    return "Obesity"


def prompt_float(message: str, positive_only: bool = False):
    while True:
        try:
            value = float(input(message).strip())
            if not math.isfinite(value):
                print("Please enter a finite number.")
                continue
            if positive_only and value <= 0:
                print("Please enter a number greater than 0.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def prompt_int(message: str, min_value: int | None = None, default: int | None = None):
    while True:
        try:
            raw = input(message).strip()
            if raw == "" and default is not None:
                return default
            value = int(raw)
            if min_value is not None and value < min_value:
                print(f"Please enter an integer greater than or equal to {min_value}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")



def main():
    session_start = datetime.datetime.now()
    actions: list[str] = []

    while True:
        print("\n=== Personal Utility Toolkit ===")
        print("1. BMI Calculator")
        print("2. Temperature Converter (C -> F)")
        print("3. Password Generator")
        print("4. Exit")

        try:
            choice = input("Choose an option (1-4): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nInput interrupted. Exiting...")
            break

        if choice == "1":
            celsius = prompt_float("Enter temperature in Celsius: ")
            fahrenheit = utils.celsius_to_fahrenheit(celsius)
            rounded_f = round(fahrenheit, 2)
            print(f"{celsius}°C = {rounded_f}°F")
            actions.append(f"Temp conversion: {celsius}°C -> {rounded_f}°F")

        elif choice == "2":
            weight = prompt_float("Enter weight in kg: ", positive_only=True)
            height = prompt_float("Enter height in meters (e.g., 1.75): ", positive_only=True)
            try:
                bmi = utils.calculate_bmi(weight, height)
            except ValueError as exc:
                print(f"Error: {exc}")
                continue
            category = classify_bmi(bmi)
            rounded_bmi = round(bmi, 2)
            print(f"BMI: {rounded_bmi} ({category})")
            actions.append(f"BMI check: {weight}kg, {height}m -> {rounded_bmi} ({category})")

        elif choice == "3":
            length = prompt_int("Enter password length (default 12): ", min_value=1, default=12)
            try:
                password = utils.generate_password(length)
            except ValueError as exc:
                print(f"Error: {exc}")
                continue
            print(f"Generated password: {password}")
            actions.append(f"Generated password (length={length})")

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")

    ended_at = datetime.datetime.now()
    print("\n=== Session Summary ===")
    print(f"Started : {session_start.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Ended   : {ended_at.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Actions ({len(actions)}):")
    if actions:
        for i, entry in enumerate(actions, start=1):
            print(f"  {i}. {entry}")
    else:
        print("  No actions performed.")


if __name__ == "__main__":
    main()