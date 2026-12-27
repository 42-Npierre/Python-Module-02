class GardenError(Exception):
    def __init__(self, errormessage: str = "Unknown garden error") -> None:
        Exception.__init__(self, errormessage)


class PlantError(GardenError):
    def __init__(self, errormessage: str = "Unknown plant error") -> None:
        GardenError.__init__(self, errormessage)


class WaterError(GardenError):
    def __init__(self, errormessage: str = "Unknown water error") -> None:
        GardenError.__init__(self, errormessage)


def plant_wilting(is_wilting: bool, name: str) -> None:
    if (is_wilting):
        raise PlantError(f"The {name} plant is wilting!")


def plant_water(not_full: bool) -> None:
    if (not_full):
        raise WaterError("Not enough water in the tank!")


def test_custom_errors() -> None:
    print("=== Custom Garden Errors Demo ===")
    print()
    print("Testing PlantError...")
    try:
        plant_wilting(True, "tomato")
    except PlantError as error:
        print(f"Caught PlantError: {error}")
    else:
        print("No PlantsError")
    print()
    print("Testing WaterError...")
    try:
        plant_water(True)
    except WaterError as error:
        print(f"Caught WaterError: {error}")
    else:
        print("No WaterError")
    print()
    print("Testing catching all garden errors...")
    try:
        plant_wilting(True, "tomato")
    except GardenError as error:
        print(f"Caught GardenError: {error}")
    else:
        print("No GardenError")
    try:
        plant_water(True)
    except GardenError as error:
        print(f"Caught GardenError: {error}")
    else:
        print("No GardenError")
    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    test_custom_errors()
