from guitar import Guitar

FILENAME = "guitars.csv"


def main():
    """Main program for managing a collection of guitars."""
    guitars = load_guitars(FILENAME)

    print("Guitars:")
    display_guitars(guitars)

    # Sort guitars (Guitar must implement __lt__ for correct sorting)
    guitars.sort()
    print("\nGuitars sorted by year:")
    display_guitars(guitars)

    print("\nAdd new guitars:")
    add_new_guitars(guitars)

    save_guitars(FILENAME, guitars)
    print(f"Guitars saved to {FILENAME}")


def load_guitars(filename):
    """
    Load guitars from a CSV file.

    Args:
        filename (str): Name of the CSV file.

    Returns:
        list[Guitar]: A list of Guitar objects.
    """
    guitars = []
    with open(filename, 'r') as file:
        for line in file:
            name, year, cost = line.strip().split(',')
            guitars.append(Guitar(name, int(year), float(cost)))
    return guitars


def save_guitars(filename, guitars):
    """
    Save a list of Guitar objects to a CSV file.

    Args:
        filename (str): Output file name.
        guitars (list[Guitar]): List of guitars to save.
    """
    with open(filename, 'w') as file:
        for guitar in guitars:
            file.write(f"{guitar.name},{guitar.year},{guitar.cost}\n")


def display_guitars(guitars):
    """
    Print a list of guitars.

    Args:
        guitars (list[Guitar]): Guitars to display.
    """
    for guitar in guitars:
        print(guitar)


def add_new_guitars(guitars):
    """
    Prompt the user to add one or more guitars to the list.

    Args:
        guitars (list[Guitar]): The list to add guitars into.
    """
    name = input("Name: ")
    while name:
        year = int(input("Year: "))
        cost = float(input("Cost: $"))
        guitars.append(Guitar(name, year, cost))
        name = input("Name: ")


if __name__ == "__main__":
    main()
