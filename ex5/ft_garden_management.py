#!/usr/bin/env python3
class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class GardenManager:

    def __init__(self):
        self.plants = []

    def add_plant(self, name):
        if not name:
            raise PlantError("Plant name cannot be empty!")

        self.plants.append(name.lower())
        print(f"Added {name.lower()} successfully")

    def water_plants(self):
        print("Opening watering system")
        try:
            if not self.plants:
                raise WaterError("No plants to water!")

            for plant in self.plants:
                print(f"Watering {plant} - success")

        finally:
            print("Closing watering system (cleanup)")

    def check_plant_health(self, name, water, sun):
        if water > 10:
            raise PlantError(f"Water level {water} is too high (max 10)")
        if water < 1:
            raise PlantError(f"Water level {water} is too low (min 1)")

        if sun < 2 or sun > 12:
            raise PlantError("Sunlight hours out of range")

        print(f"{name}: healthy (water: {water}, sun: {sun})")

    def simulate_tank_problem(self):
        raise GardenError("Not enough water in tank")


def test_garden_management():
    print("=== Garden Management System ===")
    print()
    gm = GardenManager()

    print("Adding plants to garden...")
    try:
        gm.add_plant("tomato")
        gm.add_plant("lettuce")
        gm.add_plant("")
    except PlantError as e:
        print(f"Error adding plant: {e}")
    print()
    print("Watering plants...")
    gm.water_plants()
    print()
    print("Checking plant health...")
    try:
        gm.check_plant_health("tomato", 5, 8)
        gm.check_plant_health("lettuce", 15, 8)
    except PlantError as e:
        print(f"Error checking lettuce: {e}")
    print()
    print("Testing error recovery...")
    try:
        gm.simulate_tank_problem()
    except GardenError as e:
        print(f"Caught GardenError: {e}")

    print("System recovered and continuing...")
    print()
    print("Garden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
