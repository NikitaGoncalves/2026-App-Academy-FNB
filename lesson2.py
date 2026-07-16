# Creating a professional system email generator

print("=" * 50)
print("Welcome to the Email Generator System")
print("=" * 50)

first = input("Enter your first name:  ").strip()
last = input("Enter your last name:  ").strip()
department = input("Enter your department:  ").strip()

username = f"{first[0]}{last}"
email = f"{username.lower()}@university.co.za"

print("\n" + "=" * 50)
print("Email Information:")
print("=" * 50)
print(f"Full Name: {first} {last}")
print(f"Department: {department}")
print(f"Username: {username.lower()}")
print(f"Your email is: {email}")
print("=" * 50)
