# Student Result Analyzer

def get_positive_int(prompt: str):
    """Keep asking until the user enters a valid non-negative integer."""
    while True:
        raw = input(prompt).strip()
        if raw.isdigit():
            return int(raw)
        print("Please enter a valid number (e.g., 0, 12, 75).")


def grade_from_score(score: int):
    """Simple grading logic (edit if you want a different scale)."""
    if score >= 70:
        return "A"
    if score >= 60:
        return "B"
    if score >= 50:
        return "C"
    if score >= 45:
        return "D"
    if score >= 40:
        return "E"
    return "F"


def main():
    print("Student Result Analyzer")
    print("-" * 21)

    student_name = input("Enter student name: ").strip()
    if not student_name:
        student_name = "Student"

    num_subjects = get_positive_int("How many subjects? ")

    if num_subjects == 0:
        print("No subjects entered. Exiting.")
        return

    scores = []
    for i in range(1, num_subjects + 1):
        score = get_positive_int(f"Enter score for subject {i} (0-100): ")

        while score > 100:
            print("Score should be between 0 and 100.")
            score = get_positive_int(f"Re-enter score for subject {i} (0-100): ")

        scores.append(score)

    total = sum(scores)
    avg = total / len(scores)
    highest = max(scores)
    lowest = min(scores)

    status = "PASS" if avg >= 50 else "FAIL"

    print("\nResult Summary")
    print("-"*15)
    print(f"Name: {student_name}")
    print(f"Subjects: {len(scores)}")
    print(f"Total: {total}")
    print(f"Average: {avg:.2f}")
    print(f"Highest: {highest}")
    print(f"Lowest: {lowest}")
    print(f"Status: {status}")

    # print the grade for each subject
    print("\nSubject Grades")
    print("-"*15)
    for idx, score in enumerate(scores, start=1):
        print(f"Subject {idx}: {score} - {grade_from_score(score)}")


if __name__ == "__main__":
    main()
