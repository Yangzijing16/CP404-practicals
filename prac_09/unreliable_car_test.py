"""Test suite for UnreliableCar."""

from unreliable_car import UnreliableCar


def main():
    reliable_car = UnreliableCar("Reliable One", 100, 90.0)
    unreliable_car = UnreliableCar("Old Clunker", 100, 10.0)

    print("Testing reliable car (90%):")
    successful_drives = 0
    for _ in range(100):
        distance_driven = reliable_car.drive(10)
        if distance_driven > 0:
            successful_drives += 1
    print(f"Successful drives: {successful_drives}/100")

    print("\nTesting unreliable car (10%):")
    successful_drives = 0
    unreliable_car.fuel = 1000  # refill
    for _ in range(100):
        distance_driven = unreliable_car.drive(10)
        if distance_driven > 0:
            successful_drives += 1
    print(f"Successful drives: {successful_drives}/100")


if __name__ == "__main__":
    main()