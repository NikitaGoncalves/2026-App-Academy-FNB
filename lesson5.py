# lesson5.py

# 1. Define the secret word
secret_word = "python"

# 2. Initialize attempt counter and hint status
attempts = 0
max_attempts = 7
hint_used = False

# 3. Use a loop to keep the game going
while True:
    attempts += 1

    # 4. Get user input and normalize to lowercase
    guess = input(
        "Guess the programming language we are using "
        "(or type 'hint' for help): "
    ).lower()

    # 5. Check if user wants a hint
    if guess == "hint":
        if not hint_used:
            hint_msg = (
                f"Hint: The language starts with "
                f"'{secret_word[0].upper()}' and has "
                f"{len(secret_word)} letters"
            )
            print(hint_msg)
            hint_used = True
        else:
            print("You already used your hint!")
        continue

    # 6. Check the condition
    if guess == secret_word:
        print(
            f"You guessed the correct language !!!!! "
            f"in {attempts} attempts"
        )
        break  # This exits the while loop when the guess is correct
    else:
        # 7. This prints if the guess is incorrect
        remaining = max_attempts - attempts
        print(
            f"Incorrect guess, try again !!!! "
            f"({remaining} attempts remaining)"
        )

        # 8. Check if user ran out of attempts
        if attempts >= max_attempts:
            print(f"Game Over! The correct answer was '{secret_word}'")
            break