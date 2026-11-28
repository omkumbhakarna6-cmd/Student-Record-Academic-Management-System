"""List exercises for subject names, marks and attendance."""


def main():
    subjects = [item.strip().title() for item in input("Subjects: ").split(",") if item.strip()]
    raw_marks = input("Marks for each subject: ").split(",")
    try:
        marks = [float(item.strip()) for item in raw_marks if item.strip()]
        if not subjects or not marks or len(subjects) != len(marks):
            raise ValueError
        if any(mark < 0 or mark > 100 for mark in marks):
            raise ValueError
    except ValueError:
        print("Enter equal non-empty subject and mark lists; marks must be 0-100.")
        return

    print("Subjects:", subjects)
    print("Marks:", marks)
    subjects.append("Additional Subject")
    print("After append:", subjects)
    print("Sorted subjects:", sorted(subjects))
    print("Highest mark:", max(marks))
    print("Lowest mark:", min(marks))
    print("Average:", sum(marks) / len(marks))


if __name__ == "__main__":
    main()
