def kmh_to_ms(speed_kmh):
    """Convert speed from km/h to m/s."""
    return speed_kmh / 3.6


def main():
    test_speed = 90
    print(f"{test_speed} km/h = {kmh_to_ms(test_speed):.2f} m/s")


if __name__ == "__main__":
    main()