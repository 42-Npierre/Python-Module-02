class GardenError(Exception):
    def __init__(self, errormessage: str = "Unknown garden error") -> None:
        Exception.__init__(self, errormessage)


class PlantError(GardenError):
    def __init__(self, errormessage: str = "Unknown plant error") -> None:
        GardenError.__init__(self, errormessage)


def water_plant(plant_name: str) -> None:
    if (str.capitalize(plant_name) != plant_name):
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
    else:
        print(f"Watering {plant_name}: [OK]")


def test_watering_system(plants: list[str]) -> None:
    print("Opening watering system")
    try:
        for p in plants:
            try:
                water_plant(p)
            except PlantError as error:
                print(f"Caught PlantError: {error}")
                print(".. ending tests and returning to main")
                break
    finally:
        print("Closing watering system")


def main() -> None:
    print("=== Garden Watering System ===")
    print()
    print("Testing valid plants...")
    test_watering_system(["Tomato", "Lettuce", "Carrots"])
    print()
    print("Testing invalid plants...")
    test_watering_system(["Tomato", "lettuce", "Carrots"])
    print()
    print("Cleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
