"""Set exercises for unique departments, subjects and clubs."""


def main():
    departments = set(input("Enter departments separated by commas: ").split(","))
    departments = {item.strip().title() for item in departments if item.strip()}
    subjects_a = {item.strip().title() for item in input("Semester 1 subjects: ").split(",") if item.strip()}
    subjects_b = {item.strip().title() for item in input("Semester 2 subjects: ").split(",") if item.strip()}
    clubs = {item.strip().title() for item in input("Student clubs: ").split(",") if item.strip()}

    print("Unique departments:", departments)
    print("All subjects (union):", subjects_a | subjects_b)
    print("Common subjects (intersection):", subjects_a & subjects_b)
    print("Only semester 1 (difference):", subjects_a - subjects_b)
    print("Unique clubs:", clubs)


if __name__ == "__main__":
    main()
