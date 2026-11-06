import inspect
import sys


def fahrenheit_to_celsius(fahrenheit):
    """Converts from Fahrenheit to Celsius."""
    return round((fahrenheit - 32) * (5/9), 2)


def fahrenheit_to_kelvin(fahrenheit):
    """Converts from Fahrenheit to Kelvin."""
    return round(fahrenheit_to_celsius(fahrenheit) + 273.15, 2)


def celsius_to_fahrenheit(celsius):
    """Converts from Celsius to Fahrenheit."""
    return round((celsius * 9 / 5) + 32, 2)


def kelvin_to_fahrenheit(kelvin):
    """Converts from Kelvin to Fahrenheit."""
    return round(((kelvin - 273.15) * (9/5)) + 32, 2)


def main():
    welcome_screen = inspect.cleandoc("""
    Welcome to the Temperature Application 🌡
    
    This app can convert Fahrenheit to and from Celsius
    or Kelvin.
    
    Select one of the options:
    
    1. Convert Fahrenheit to Celsius
    2. Convert Fahrenheit to Kelvin
    3. Convert Celsius to Fahrenheit
    4. Convert Kelvin to Fahrenheit
    """)
    print(welcome_screen, '\n')
    user_choice = int(input("Enter your choice: "))
    if user_choice < 1 or user_choice > 4:
        print("Invalid Input")
        return None # Exits the function
    value = float(input("Enter the temperature to convert: "))
    pass  # Placeholder - Complete this function
    return None  # main() should return None


if __name__ == "__main__":
    main()
