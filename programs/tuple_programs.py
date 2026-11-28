"""Tuple exercises for fixed student identifiers."""


def main():
    roll = input("Roll number: ").strip()
    registration = input("Registration number: ").strip()
    dob = input("Date of birth (DD-MM-YYYY): ").strip()

    identifiers = (roll, registration, dob)  # tuple packing
    roll_value, registration_value, dob_value = identifiers  # unpacking

    print("Student identifiers:", identifiers)
    print("Roll number:", roll_value)
    print("Registration number:", registration_value)
    print("Date of birth:", dob_value)
    print("Roll number occurs:", identifiers.count(roll_value), "time(s)")
    print("DOB index:", identifiers.index(dob_value))
    print("Tuple is immutable: its elements cannot be reassigned.")


if __name__ == "__main__":
    main()
