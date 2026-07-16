# lesson4_collections.py

def main():
    # 1. A dictionary to store VIP info (Key = Name, Value = Membership Level)
    vip_list = {
        "alice": "Gold",
        "bob": "Silver",
        "charlie": "Platinum"
    }

    print("--- VIP Access System ---")

    # 2. Get user input
    user_name = input("Enter your name: ").lower()
    age = int(input("Enter your age: "))

    # 3. Process data using iteration and conditional logic
    # .get() is a safe way to check for a key in a dictionary
    membership = vip_list.get(user_name)

    if age >= 18 and membership:
        print(f"Access granted! Welcome, {user_name.capitalize()}.")
        print(f"Your status is: {membership} member.")
    elif age >= 18:
        print("Access granted to the general section.")
    else:
        print("Access denied: You must be 18 or older.")


if __name__ == "__main__":
    main()
