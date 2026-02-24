#!/usr/bin/env python3
def garden_operations(operation):
    actions = {
        "value": lambda: int("abc"),
        "zero": lambda: 10 / 0,
        "file": lambda: open("missing.txt"),
        "key": lambda: {"flowers": 10}["missing_plant"]
    }

    actions[operation]()


def test_error_types():
    print("=== Garden Error Types Demo ===")
    print()
    print("Testing ValueError...")
    try:
        garden_operations("value")
    except ValueError:
        print("Caught ValueError: invalid literal for int()")
    print()

    print("Testing ZeroDivisionError...")
    try:
        garden_operations("zero")
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero")
    print()

    print("Testing FileNotFoundError...")
    try:
        garden_operations("file")
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: No such file '{e.filename}'")
    print()

    print("Testing KeyError...")
    try:
        garden_operations("key")
    except KeyError as e:
        print(f"Caught KeyError: {e}")
    print()

    print("Testing multiple errors together...")
    try:
        garden_operations("value")
    except (ValueError, ZeroDivisionError):
        print("Caught an error, but program continues!")
    print()

    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
