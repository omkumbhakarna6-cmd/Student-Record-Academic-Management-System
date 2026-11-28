"""String exercises used in student profiles."""


def main():
    name = input("Enter student name: ").strip()
    department = input("Enter department: ").strip()
    email = input("Enter email ID: ").strip()
    address = input("Enter address: ").strip()

    print("Formatted name:", name.title())
    print("Department in uppercase:", department.upper())
    print("Email in lowercase:", email.lower())
    print("Address word count:", len(address.split()))
    print("Email contains @:", "@" in email)
    print("Name starts with:", name[:1].upper())


if __name__ == "__main__":
    main()
