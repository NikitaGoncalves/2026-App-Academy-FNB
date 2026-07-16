# 1. The data structure: A list of dictionaries
students = [
    {"name": "Thabo", "maths": 85, "english": 78, "science": 92},
    {"name": "Sarah", "maths": 45, "english": 60, "science": 55},
    {"name": "John", "maths": 90, "english": 88, "science": 95},
    {"name": "Priya", "maths": 65, "english": 70, "science": 68},
    {"name": "Leo", "maths": 30, "english": 40, "science": 35}
]


def get_grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "F"


# 2. Processing results
results = []
all_averages = []

for s in students:
    avg = (s["maths"] + s["english"] + s["science"]) / 3
    all_averages.append(avg)

    grade = get_grade(avg)
    status = "Pass" if avg >= 50 else "Fail"
    results.append(
        {
            "name": s["name"],
            "average": avg,
            "grade": grade,
            "status": status,
        }
    )

# 3. Class Statistics (with ZeroDivision safety guard)
if all_averages:
    class_avg = sum(all_averages) / len(all_averages)
    highest = max(all_averages)
    lowest = min(all_averages)
else:
    class_avg = highest = lowest = 0

# 4. Display Report
print("\nGrade Report")
print("-" * 40)
for r in results:
    print(
        f"Name: {r['name']}, "
        f"Average: {r['average']:.2f}, "
        f"Grade: {r['grade']}, "
        f"Status: {r['status']}"
    )

print("-" * 40)
print(f"Class Average: {class_avg:.2f}")
print(f"Highest: {highest:.2f}")
print(f"Lowest: {lowest:.2f}")
