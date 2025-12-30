# Study Track Predictor - Interactive Version
# Works in VS Code
# Author: Chaithanya Seshamsetti

def calculate_score(marks, attendance, assignments):
    """
    Weighted score calculation:
    Marks: 50%, Attendance: 20%, Assignments: 30%
    """
    return (marks * 0.5) + (attendance * 0.2) + (assignments * 0.3)

def categorize_performance(score):
    if score >= 80:
        return "Excellent"
    elif score >= 65:
        return "Good"
    elif score >= 50:
        return "Average"
    else:
        return "Poor"

def student_analysis(name, marks, attendance, assignments):
    score = calculate_score(marks, attendance, assignments)
    category = categorize_performance(score)

    print("\n===================================")
    print(f"📘 Student Report: {name}")
    print("===================================")
    print(f"Marks: {marks}/100")
    print(f"Attendance: {attendance}%")
    print(f"Assignments: {assignments}/100")
    print(f"Overall Score: {score:.2f} → {category}")

    # Friendly feedback
    if category == "Excellent":
        print("🌟 Great job! Keep up the consistency in all areas.")
    elif category == "Good":
        print("👍 You're doing well. Focus a bit more on assignments or marks to reach excellence.")
    elif category == "Average":
        print("📈 You’re on track, but need improvement. Try to study regularly and submit assignments on time.")
    else:
        print("⚠️ Needs attention. Work on marks and assignments, and attend classes regularly to improve.")

# -------------------------------
# Main Program
# -------------------------------
print("===== Study Track Predictor =====")

# Ask how many students to analyze
num_students = int(input("Enter number of students: "))

for i in range(num_students):
    print(f"\n--- Enter details for Student {i+1} ---")
    name = input("Name: ")
    marks = int(input("Marks (out of 100): "))
    attendance = int(input("Attendance percentage: "))
    assignments = int(input("Assignments score (out of 100): "))

    student_analysis(name, marks, attendance, assignments)
