#!/usr/bin/env python3
def check_temperature(temp_str: str):
    try:
        temp = float(temp_str)
    except ValueError:
        raise ValueError(f"Error: '{temp_str}' is not a valid number.")

    if temp < 0:
        raise ValueError(f"Error: {int(temp)}"
                         "°C is too cold for the plant (min 0°C)")
    if temp > 40:
        raise ValueError(f"Error: {int(temp)}"
                         "°C is too hot for the plant (max 40°C)")

    return temp


def test_temperature_input():
    print("=== Garden Temperature Checker ===")
    print()
    temp_values = ["25", "abc", "100", "-50"]

    for value in temp_values:
        print(f"Testing temperature: {value}")
        try:
            result = check_temperature(value)
            print(f"Temperature {int(result)}°C is perfect for the plants!")
            print()
        except ValueError as error:
            print(error)
            print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature_input()
