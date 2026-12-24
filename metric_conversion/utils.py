import random
import string

# convert celsius values to fahrenheit
def celsius_to_fahrenheit(c : float):
    fahrenheit_temperature = (c * 9 / 5) + 32
    return fahrenheit_temperature

# calculate bmi with valid whole numbers
def calculate_bmi(weight_kg: float, height_m: float):
    if weight <= 0 or height_m <= 0:
        raise ValueError ("Weight and Height must be positive numbers.")
    bmi = weight_kg / (height_m ** 2)
    return bmi

# generate a password
def generate_password(length: int=12):
    if length < 1:
        raise ValueError ("Password lenght must be at least 1.")
    return length