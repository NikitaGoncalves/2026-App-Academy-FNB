# phone_directory.py

# 1. Create a dictionary with contacts
# We store phone numbers as strings to preserve the leading '0'
contacts = {
    "Alice": "0821112222",
    "Bob": "0832223333",
    "Charlie": "0843334444",
    "David": "0854445555",
    "Emma": "0865556666"
}


def display_contacts():
    print("\nCurrent contacts:")
    for name, number in contacts.items():
        print(f"- {name}: {number}")
    print()


def search_contact(name):
    if name in contacts:
        print(f"Found! {name}'s number is {contacts[name]}")
    else:
        print("Contact not found.")


def add_contact(name, number):
    if name in contacts:
        print(f"{name} already exists in the directory.")
    else:
        contacts[name] = number
        print(f"Added {name} with number {number}.")


def remove_contact(name):
    if name in contacts:
        del contacts[name]
        print(f"Removed {name} from the directory.")
    else:
        print("Contact not found.")


def main():
    while True:
        print("\nPhone Directory")
        print("1. Display all contacts")
        print("2. Search for a contact")
        print("3. Add a new contact")
        print("4. Remove a contact")
        print("5. Exit")
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            display_contacts()
        elif choice == "2":
            name_to_search = input(
                "Enter the name of the friend you want to look up: "
            )
            search_contact(name_to_search)
        elif choice == "3":
            name_to_add = input("Enter a name to add: ")
            number_to_add = input("Enter the phone number: ")
            add_contact(name_to_add, number_to_add)
        elif choice == "4":
            name_to_remove = input("Enter the name to remove: ")
            remove_contact(name_to_remove)
        elif choice == "5":
            print("Exiting phone directory.")
            break
        else:
            print("Invalid option. Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()

    
    
    