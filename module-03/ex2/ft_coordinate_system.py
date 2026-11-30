def parse_coors(user_input: str) -> tuple[float, float, float] | None:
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
        coords = parse_coors(user_input)
        if coords is not None:
            return coords
