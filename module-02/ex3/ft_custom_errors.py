class GardenError(Exception):
    def __init__(self, message: str = "Unknown gardeb error") -> None:
        self.message = message


class PlantError(GardenError):
    def __init__(self, message="Unknown plant error!") -> None:
        self.message = message


class WaterError(GardenError):
    def __init__(self, message="Unknown watter error!") -> None:
        self.message = message


def check_plant() -> None:
    raise PlantError("The tomato plant is wilting!")


def check_watter() -> None:
    raise WaterError("Not enough water in the tank!")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")

    print("Testing PlantError...")
    try:
        check_plant()
    except PlantError as e:
        print(f"Caught PlantError: {e}")

    print("Testing WaterError...")
    try:
        check_watter()
    except WaterError as e:
        print(f"Caught WaterError: {e}")

    print("Testing catching all garden errors...")
    for err in [check_plant, check_watter]:
        try:
            err()
        except GardenError as e:
            print(f"Caught GardenError: {e}")

    print("All custom error types work correctly!")
