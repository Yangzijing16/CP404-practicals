from datetime import datetime
from project import Project

DEFAULT_FILENAME = "projects.txt"
DATE_FORMAT_LONG = "%d/%m/%Y"
DATE_FORMAT_SHORT = "%d/%m/%y"


def main():
    """Main program controller for the project management system."""
    filename = DEFAULT_FILENAME
    projects = load_projects(filename)
    print(f"Loaded {len(projects)} projects from {filename}")

    choice = ""
    while choice != "q":
        print(menu_text())
        choice = input(">>> ").lower()

        if choice == "l":
            filename = input("Enter filename to load: ")
            projects = load_projects(filename)

        elif choice == "s":
            save_as = input("Enter filename to save: ")
            save_projects(save_as, projects)

        elif choice == "d":
            display_projects(projects)

        elif choice == "f":
            filter_by_date(projects)

        elif choice == "a":
            add_project(projects)

        elif choice == "u":
            update_project(projects)

        elif choice == "q":
            handle_quit(filename, projects)

        else:
            print("Invalid menu choice.")


def menu_text():
    """Return formatted menu text."""
    return (
        "\n- (L)oad projects\n"
        "- (S)ave projects\n"
        "- (D)isplay projects\n"
        "- (F)ilter projects by date\n"
        "- (A)dd new project\n"
        "- (U)pdate project\n"
        "- (Q)uit"
    )


def handle_quit(default_filename, projects):
    """Handle the quitting process and prompt optional save."""
    should_save = input(f"Would you like to save to {default_filename}? ").lower()
    if should_save.startswith("y"):
        save_projects(default_filename, projects)
    print("Thank you for using the project management system.")


def load_projects(filename):
    """Load projects from a tab-delimited file and return a list of Project objects."""
    projects = []
    with open(filename, "r") as file:
        file.readline()
        for line in file:
            name, start_date, priority, cost, comp = line.strip().split("\t")
            start_date = datetime.strptime(start_date, DATE_FORMAT_LONG).date()
            projects.append(Project(name, start_date, int(priority), float(cost), int(comp)))
    return projects


def save_projects(filename, projects):
    """Save a list of projects to a tab-delimited file."""
    with open(filename, "w") as file:
        file.write("Name\tStart Date\tPriority\tCost Estimate\tCompletion\n")
        for p in projects:
            file.write(
                f"{p.name}\t"
                f"{p.start_date.strftime(DATE_FORMAT_LONG)}\t"
                f"{p.priority}\t"
                f"{p.cost_estimate}\t"
                f"{p.completion_percentage}\n"
            )


def display_projects(projects):
    """Display incomplete and completed projects sorted by priority."""
    incomplete = sorted([p for p in projects if not p.is_completed()])
    completed = sorted([p for p in projects if p.is_completed()])

    print("Incomplete projects:")
    for p in incomplete:
        print(f"  {p}")

    print("Completed projects:")
    for p in completed:
        print(f"  {p}")


def filter_by_date(projects):
    """Display projects that start after a given date."""
    date_str = input("Show projects that start after date (dd/mm/yy): ")
    filter_date = datetime.strptime(date_str, DATE_FORMAT_SHORT).date()

    filtered = sorted(
        [p for p in projects if p.starts_after(filter_date)],
        key=lambda x: x.start_date
    )

    for p in filtered:
        print(f"  {p}")


def add_project(projects):
    """Add a new project to the list."""
    print("Let's add a new project:")
    name = input("Name: ")
    start_date = datetime.strptime(input("Start date (dd/mm/yy): "), DATE_FORMAT_SHORT).date()
    priority = int(input("Priority: "))
    cost = float(input("Cost estimate: $"))
    completion = int(input("Percent complete: "))

    projects.append(Project(name, start_date, priority, cost, completion))


def update_project(projects):
    """Update the priority or completion of an existing project."""
    for index, p in enumerate(projects):
        print(f"{index} {p}")

    choice = int(input("Project choice: "))
    project = projects[choice]

    new_percentage = input("New Percentage: ")
    new_priority = input("New Priority: ")

    if new_percentage:
        project.update_completion(int(new_percentage))

    if new_priority:
        project.update_priority(int(new_priority))


# Only run main if this file is executed directly
if __name__ == "__main__":
    main()
