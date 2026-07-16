"""Tip calculator

Improved: validates input, allows custom tip percent, formats output as
currency, and supports repeating calculations until the user quits.
"""


def get_positive_float(prompt):
    while True:
        try:
            val = input(prompt).strip()
            if val.lower() in ("q", "quit", "exit"):
                return None
            num = float(val)
            if num < 0:
                print("Please enter a non-negative number.")
                continue
            return num
        except ValueError:
            print("Invalid number. Try again or type 'q' to quit.")


def format_currency(amount):
    return f"R{amount:,.2f}"


def calculate_tip(bill, tip_percent):
    tip_amount = bill * (tip_percent / 100)
    total = bill + tip_amount
    return tip_amount, total


def main():
    print("Simple Tip Calculator (type 'q' to quit at any prompt)")
    while True:
        bill = get_positive_float("Enter the bill: R")
        if bill is None:
            break

        tip_percent = get_positive_float("Enter tip percent (default 15): ")
        if tip_percent is None:
            break

        tip_amount, total = calculate_tip(bill, tip_percent)

        print("\nResults:")
        print(f"Bill: {format_currency(bill)}")
        print(f"Tip ({tip_percent:.2f}%): {format_currency(tip_amount)}")
        print(f"Total: {format_currency(total)}\n")

        again = input("Calculate another? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            break

    print("Goodbye!")


if __name__ == '__main__':
    main()