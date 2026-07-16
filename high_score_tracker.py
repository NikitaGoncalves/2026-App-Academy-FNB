# high_score_tracker.py

def main():
    print("--- Welcome to the High-Score Tracker ---")
    print("(Type 'stop' at any time to end the session)")
    # 1. Start an intentional infinite loop
    while True:
        # 2. Ask the user for their score
        user_input = input("\nEnter your game score: ").strip().lower()
        # 3. Check for the stop command
        if user_input == "stop":
            print("Game session ended!")
            break  # Exit the loop
            
        # 4. Process the score
        try:
            score = int(user_input)
            # Logic: Check for high score
            if score > 100:
                print("Wow! That’s a new high score!")
            else:
                print("Good try, keep playing!")
                
        except ValueError:
            # Handle cases where the user doesn't enter a number or 'stop'
            print("Invalid input. Enter a number or 'stop' to finish.")


if __name__ == "__main__":
    main()
