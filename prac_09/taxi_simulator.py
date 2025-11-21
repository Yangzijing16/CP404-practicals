from taxi import Taxi
from silver_service_taxi import SilverServiceTaxi


def main():
    """Taxi simulator program using the recommended menu pattern."""
    taxis = [
        Taxi("Prius", 100),
        SilverServiceTaxi("Limo", 100, 2),
        SilverServiceTaxi("Hummer", 200, 4)
    ]
    current_taxi = None
    bill = 0.0

    print("Let's drive!")
    choice = ""
    while choice != "q":
        print(f"Bill to date: ${bill:.2f}")
        print("q)uit, c)hoose taxi, d)rive")
        choice = input(">>> ").lower().strip()

        if choice == "c":
            display_taxis(taxis)
            current_taxi = choose_taxi(taxis)

        elif choice == "d":
            if current_taxi is None:
                print("You need to choose a taxi before you can drive")
            else:
                bill = drive_taxi(current_taxi, bill)

        elif choice == "q":
            print(f"Total trip cost: ${bill:.2f}")
            print("Taxis are now:")
            display_taxis(taxis, show_index=True)
            print("Thank you for using our taxi service!")

        else:
            print("Invalid option")

        print()  # blank line for readability


def display_taxis(taxis, show_index=True):
    """Display all available taxis."""
    for i, taxi in enumerate(taxis):
        prefix = f"{i} - " if show_index else ""
        print(f"{prefix}{taxi}")


def choose_taxi(taxis):
    """Let user choose a taxi and return it (or None on invalid choice)."""
    try:
        choice = int(input("Choose taxi: "))
        if 0 <= choice < len(taxis):
            print(f"Chosen: {taxis[choice].name}")
            return taxis[choice]
        else:
            print("Invalid taxi choice")
    except ValueError:
        print("Please enter a number")
    return None


def drive_taxi(taxi, current_bill):
    """Handle driving a taxi and return updated bill."""
    try:
        distance = float(input("Drive how far? "))
        if distance < 0:
            print("Distance must be non-negative")
            return current_bill
    except ValueError:
        print("Invalid distance")
        return current_bill

    taxi.start_fare()
    taxi.drive(distance)
    trip_cost = taxi.get_fare()
    current_bill += trip_cost
    print(f"Your {taxi.name} trip cost you ${trip_cost:.2f}")
    return current_bill


# Program entry point
if __name__ == "__main__":
    main()