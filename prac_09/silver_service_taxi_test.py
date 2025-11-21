"""Test suite for SilverServiceTaxi."""

from silver_service_taxi import SilverServiceTaxi


def main():
    limo = SilverServiceTaxi("Limo", 100, 2)
    limo.drive(18)
    print(limo)
    print(f"Fare: ${limo.get_fare():.2f}")  # Should be $48.80

    hummer = SilverServiceTaxi("Hummer", 200, 4)
    hummer.drive(61)
    print(hummer)
    print(f"Fare: ${hummer.get_fare():.2f}")

    assert abs(limo.get_fare() - 48.80) < 0.01
    assert abs(hummer.get_fare() - 304.60) < 0.01
    print("All tests passed!")


if __name__ == "__main__":
    main()