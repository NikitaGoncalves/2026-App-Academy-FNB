# fuel_calculator.py

def main():
    print("--- South African Fuel Cost Calculator ---")

    # 1. Collect inputs and convert to float immediately
    # We use float() because distances and prices often include decimals
    try:
        km = float(input("Enter kilometers to drive: "))
        price = float(input(
            "Enter current petrol price per liter (e.g., 22.45): R"))

        # 2. Formula: 1 liter for every 10km
        liters_needed = km / 10

        # 3. Calculate total cost
        total_cost = liters_needed * price

        # 4. Format and display using f-strings and round()
        print("\nTrip Summary:")
        print(f"Distance: {km} km")
        print(f"Fuel required: {liters_needed:.2f} liters")
        print(f"Total estimated cost: R{round(total_cost, 2)}")

    except ValueError:
        print("Error: Please enter valid numeric values.")


if __name__ == "__main__":
    main()
