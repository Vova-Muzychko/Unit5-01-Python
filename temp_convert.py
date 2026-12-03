#!/usr/bin/env python3
# Created by: Vova M
# Created on: December 3, 2026
# This program converts Celsius to Fahrenheit using a function.


def fahrenheit():
    # Get temperature in Celsius from the user
    celsius = float(input("Enter temperature in Celsius: "))

    # Calculate Fahrenheit
    temp_fahrenheit = (9 / 5) * celsius + 32

    # Display the result
    print(f"{celsius}°C is equal to {temp_fahrenheit}°F.")


def main():
    # Call the fahrenheit function
    fahrenheit()


if __name__ == "__main__":
    main()
