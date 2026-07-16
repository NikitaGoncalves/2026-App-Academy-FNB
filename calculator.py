# calculator.py

def main():
    print("--- Multi-Function Calculator ---")

    # 1. Collect inputs using float casting
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Error: Please enter valid numeric values.")
        return

    # 2. Perform calculations
    add = num1 + num2
    sub = num1 - num2
    mult = num1 * num2

    # 3. Handle division by zero
    if num2 != 0:
        div = num1 / num2
        floor_div = num1 // num2
        mod = num1 % num2
    else:
        div = "Undefined (Div by 0)"
        floor_div = "Undefined (Div by 0)"
        mod = "Undefined (Div by 0)"

    # 4. Display results in a formatted table using f-strings
    print("\n" + "="*30)
    print(f"{'Operation':<15} | {'Result':<10}")
    print("-"*30)

    # Using conditional formatting for rounded results
    print(f"{'Addition':<15} | {round(add, 2):<10}")
    print(f"{'Subtraction':<15} | {round(sub, 2):<10}")
    print(f"{'Multiplication':<15} | {round(mult, 2):<10}")

    if isinstance(div, float):
        print(f"{'Division':<15} | {round(div, 2):<10}")
        print(f"{'Floor Division':<15} | {round(floor_div, 2):<10}")
        print(f"{'Modulus':<15} | {round(mod, 2):<10}")
    else:
        print(f"{'Division':<15} | {div}")
        print(f"{'Floor Division':<15} | {floor_div}")
        print(f"{'Modulus':<15} | {mod}")

    print("="*30)


if __name__ == "__main__":
    main()
