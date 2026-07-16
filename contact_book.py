# contact_book.py

contacts = []


def add_contact():
    name = input("Name: ")
    phone = input("Phone: ")
    email = input("Email: ")
    contacts.append({"name": name, "phone": phone, "email": email})
    print("Contact added!")


def search_contact(name):
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            return contact
    return None


def delete_contact(name):
    contact = search_contact(name)
    if contact:
        contacts.remove(contact)
        print(f"{name} deleted.")
    else:
        print("Contact not found.")


def view_all():
    if not contacts:
        print("Contact book is empty.")
    for c in contacts:
        print(f"Name: {c['name']} | Phone: {c['phone']} | Email: "
              f"{c['email']}")


def main():
    while True:
        print("\n--- Contact Book Menu ---")
        choice = input("1: Add, 2: Search, 3: Delete, 4: View All, "
                       "5: Exit\nChoice: ")

        if choice == '1':
            add_contact()
        elif choice == '2':
            name = input("Enter name to search: ")
            result = search_contact(name)
            print(result if result else "Not found.")
        elif choice == '3':
            name = input("Enter name to delete: ")
            delete_contact(name)
        elif choice == '4':
            view_all()
        elif choice == '5':
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
