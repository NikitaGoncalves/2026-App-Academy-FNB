# string_formatter.py

def main():
    # 1. Collect user input
    first_name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")
    bio = input("Enter your short bio: ")

    # 2. Create username (First initial + last name in lowercase)
    # first_name[0] gets the first character, .lower() ensures it is lowercase
    username = (first_name[0] + last_name).lower()

    # 3. Format full name
    full_name = f"{first_name} {last_name}".title()

    # 4. Clean bio (remove whitespace and replace 'I am')
    clean_bio = bio.strip().replace("I am", "I'm")

    # 5. Count bio characters
    bio_length = len(clean_bio)

    # 6. Display formatted output using f-strings
    print("\n" + "="*30)
    print("      USER PROFILE")
    print("="*30)
    print(f"Full Name: {full_name}")
    print(f"Username:  {username}")
    print(f"Bio:       {clean_bio}")
    print(f"Bio count: {bio_length} characters")
    print("="*30)


if __name__ == "__main__":
    main()
