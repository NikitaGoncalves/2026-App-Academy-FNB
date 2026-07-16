# lesson6_practice.py

# A dictionary storing student info
student = {
    "name": "Thabo",
    "age": 25,
    "course": "Intro to Python"
}


def main():
    while True:
        print("\n--- Student Portal ---")
        print("1. View Student Name")
        print("2. View Full Profile")
        print("3. Exit")
        
        choice = input("Select an option (1-3): ")

        # Using conditional logic (if/elif/else) to handle menu choices
        if choice == '1':
            print(f"Student Name: {student['name']}")

        elif choice == '2':
            # Iterating through the dictionary
            for key, value in student.items():
                print(f"{key.capitalize()}: {value}")

        elif choice == '3':
            print("Exiting portal. Goodbye!")
            break  # Exits the infinite loop

        else:
            print("Invalid selection, please try again.")


if __name__ == "__main__":
    main()
