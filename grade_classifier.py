# grade_classifier.py


def main():
    print("--- Student Grade Classifier ---")

    # 1. Collection
    name = input("Enter learner's name: ")
    # Using float() to ensure we can handle decimal marks
    m1 = float(input("Enter mark for Subject 1: "))
    m2 = float(input("Enter mark for Subject 2: "))
    m3 = float(input("Enter mark for Subject 3: "))

    # 2. Calculation
    average = (m1 + m2 + m3) / 3

    # 3. Grade Assignment (if/elif/else)
    if average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    # 4. Status Assignment
    if average >= 50:
        status = "Pass"
    else:
        status = "Fail"

    # 5. Intervention Check (nested or separate checks)
    needs_intervention = []
    if m1 < 40:
        needs_intervention.append("Subject 1")
    if m2 < 40:
        needs_intervention.append("Subject 2")
    if m3 < 40:
        needs_intervention.append("Subject 3")

    # 6. Report Card Display
    print(f"\n--- Report Card for {name} ---")
    print(f"Average: {average:.2f}")
    print(f"Grade: {grade}")
    print(f"Status: {status}")

    if needs_intervention:
        print(f"Flagged for Intervention: {', '.join(needs_intervention)}")
    else:
        print("Flagged for Intervention: None")


if __name__ == "__main__":
    main()
