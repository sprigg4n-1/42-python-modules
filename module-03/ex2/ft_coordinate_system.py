import math


def parse_coords(user_input: str) -> tuple[float, float, float] | None:
    parts = user_input.split(",")

    try:
        x_crd, y_crd, z_crd = parts
    except ValueError:
        print("Invalid syntax")
        return None

    coords: list[float] = []
    for crd in (x_crd, y_crd, z_crd):
        try:
            coords.append(float(crd))
        except ValueError as e:
            print(f"Error on parameter '{crd.strip()}': {e}")
            return None

    return (coords[0], coords[1], coords[2])


def get_player_pos() -> tuple[float, float, float]:
    while True:
        user_input = input(
            "Enter new coordinates as floats in format 'x,y,z': ")
        coords = parse_coords(user_input)
        if coords is not None:
            return coords


if __name__ == "__main__":
    print("=== Game Coordinate System ===")

    print("\nGet a first set of coordinates")
    cords_first = get_player_pos()
    x1, y1, z1 = cords_first
    dist_to_center = math.sqrt((x1 - 0) ** 2 +
                               (y1 - 0) ** 2 + (z1 - 0) ** 2)
    print(f"Got a first tuple: {cords_first}")
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    print(f"Distance to center: {round(dist_to_center, 4)}")

    print("\nGet a second set of coordinates")
    cords_second = get_player_pos()
    x2, y2, z2 = cords_second
    dist_btw_sets = math.sqrt((x2 - x1) ** 2 +
                              (y2 - y1) ** 2 + (z2 - z1) ** 2)
    print(
        f"Distance between the 2 sets "
        f"of coordinates: {round(dist_btw_sets, 4)}")
