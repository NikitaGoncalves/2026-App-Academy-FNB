# secure_password_hint.py

def main():
    # 1. Ask the user for their password
    raw_password = input("Enter your secret password: ")

    # 2. Use .strip() to clean up accidental spaces
    password = raw_password.strip()

    # 3. Validate that some password text was entered
    if not password:
        print("No password entered. Please try again with a valid password.")
        return

    # 4. Grab the first and last letter using indexing
    # Index 0 is the first letter, index -1 is the last letter
    first_letter = password[0]
    last_letter = password[-1]

    VOWELS = set("aeiou")

    # 5. Determine a length-based hint and character counts
    length_hint = (
        "short"
        if len(password) < 6
        else "moderate"
        if len(password) < 12
        else "long"
    )
    vowel_count = sum(1 for c in password.lower() if c in VOWELS)
    digit_count = sum(1 for c in password if c.isdigit())
    symbol_count = sum(1 for c in password if not c.isalnum())

    # 6. Print the hint using an f-string with .upper()
    print(
        f"Your password hint: It starts with {first_letter.upper()} "
        f"and ends with {last_letter.upper()}. "
        f"It is a {length_hint} password containing {vowel_count} "
        f"vowel(s), {digit_count} digit(s), and {symbol_count} symbol(s)."
    )


if __name__ == "__main__":
    main()
