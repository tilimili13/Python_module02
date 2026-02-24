#!/usr/bin/env python3
def water_plants(plant_list):
    print("Opening watering system...")

    try:
        for plant in plant_list:
            if plant is None:
                raise ValueError("Cannot water None - invalid plant!")

            print(f"Watering {plant}")

    except ValueError as e:
        print(f"Error: {e}")

    finally:
        print("Closing watering system (cleanup)")


def testing_watering_system():
    print("=== Garden Watering System ===")
    print()
    print("Testing normal watering...")
    good_plants = ["tomato", "lettuce", "carrot"]
    water_plants(good_plants)
    print("Watering completed successfully!")
    print()
    print("Testing with errors...")
    bad_plants = ["tomato", None, "carrots"]
    water_plants(bad_plants)
    print()
    print("Cleanup always happen, even with errors!")


if __name__ == "__main__":
    testing_watering_system()
