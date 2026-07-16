# atm_simulator.py

def main():
    # 1. Fixed balance
    balance = 500.0

    print("--- Welcome to the Smart ATM ---")
    print(f"Current balance: R{balance:.2f}")

    # 2. Collect user input
    try:
        withdrawal = float(input("Enter amount to withdraw: R"))

        # 3. Logic for invalid amounts (Negative or Zero)
        if withdrawal <= 0:
            print("Invalid amount. You must withdraw more than R0.")

        # 4. Logic for successful withdrawal
        elif withdrawal <= balance:
            balance -= withdrawal
            print(f"Withdrawal successful! Remaining balance: R{balance:.2f}")

        # 5. Logic for insufficient funds
        else:
            print("Declined. Insufficient funds.")

    except ValueError:
        print("Error: Please enter a valid numeric amount.")


if __name__ == "__main__":
    main()
