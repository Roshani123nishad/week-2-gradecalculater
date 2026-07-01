# ==========================================================
# STUDENT GRADE CALCULATOR
# Week-2 Python Project
# Name: Roshani Nishad
# ==========================================================

import os

# ----------------------------------------------------------
# Function to calculate grade and comment
# ----------------------------------------------------------

def calculate_grade(average):

    if average >= 90:
        return "A", "Excellent! Keep up the great work."

    elif average >= 80:
        return "B", "Very Good! You're doing well."

    elif average >= 70:
        return "C", "Good. Room for improvement."

    elif average >= 60:
        return "D", "Needs Improvement. Study harder."

    else:
        return "F", "Failed. Please seek help from teacher."


# ----------------------------------------------------------
# Function for valid marks input
# ----------------------------------------------------------

def get_valid_marks(subject):

    while True:

        try:
            marks = float(input(f"Enter {subject} Marks (0-100): "))

            if 0 <= marks <= 100:
                return marks

            else:
                print("Marks must be between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter numeric value.")


# ----------------------------------------------------------
# Function to get valid number of students
# ----------------------------------------------------------

def get_number_of_students():

    while True:

        try:
            number = int(input("Enter Number of Students: "))

            if number > 0:
                return number

            else:
                print("Please enter a positive number.")

        except ValueError:
            print("Invalid Input!")


# ----------------------------------------------------------
# Function to collect student details
# ----------------------------------------------------------

def collect_student_data():

    names = []
    marks_list = []
    results = []

    total_students = get_number_of_students()

    for i in range(total_students):

        print("\n")
        print("=" * 40)
        print(f"Student {i + 1}")
        print("=" * 40)

        while True:

            name = input("Enter Student Name: ").strip()

            if name != "":
                break

            print("Name cannot be empty.")

        math = get_valid_marks("Math")
        science = get_valid_marks("Science")
        english = get_valid_marks("English")

        average = (math + science + english) / 3

        grade, comment = calculate_grade(average)

        names.append(name)

        marks_list.append(
            {
                "Math": math,
                "Science": science,
                "English": english,
            }
        )

        results.append(
            {
                "Average": average,
                "Grade": grade,
                "Comment": comment,
            }
        )

    return names, marks_list, results


# ----------------------------------------------------------
# Function to display all student results
# ----------------------------------------------------------

def display_results(names, marks_list, results):

    print("\n")
    print("=" * 90)
    print("STUDENT RESULT SUMMARY")
    print("=" * 90)

    print(
        f"{'Name':<15}"
        f"{'Math':>10}"
        f"{'Science':>10}"
        f"{'English':>10}"
        f"{'Average':>12}"
        f"{'Grade':>8}"
    )

    print("-" * 90)

    for i in range(len(names)):

        print(
            f"{names[i]:<15}"
            f"{marks_list[i]['Math']:>10.1f}"
            f"{marks_list[i]['Science']:>10.1f}"
            f"{marks_list[i]['English']:>10.1f}"
            f"{results[i]['Average']:>12.1f}"
            f"{results[i]['Grade']:>8}"
        )

    print("=" * 90)


# ----------------------------------------------------------
# Function to display class statistics
# ----------------------------------------------------------

def class_statistics(names, results):

    averages = []

    for item in results:
        averages.append(item["Average"])

    class_average = sum(averages) / len(averages)

    highest = max(averages)
    lowest = min(averages)

    highest_index = averages.index(highest)
    lowest_index = averages.index(lowest)

    print("\n")
    print("=" * 50)
    print("CLASS STATISTICS")
    print("=" * 50)

    print(f"Total Students : {len(names)}")
    print(f"Class Average  : {class_average:.2f}")
    print(f"Highest Average: {highest:.2f} ({names[highest_index]})")
    print(f"Lowest Average : {lowest:.2f} ({names[lowest_index]})")

    print("=" * 50)




    # ----------------------------------------------------------
# Function to search student by name
# ----------------------------------------------------------

def search_student(names, marks_list, results):

    print("\n========== SEARCH STUDENT ==========")

    search_name = input("Enter student name to search: ").strip().lower()

    found = False

    for i in range(len(names)):

        if names[i].lower() == search_name:

            print("\nStudent Found!")
            print("-" * 40)
            print(f"Name     : {names[i]}")
            print(f"Math     : {marks_list[i]['Math']}")
            print(f"Science  : {marks_list[i]['Science']}")
            print(f"English  : {marks_list[i]['English']}")
            print(f"Average  : {results[i]['Average']:.2f}")
            print(f"Grade    : {results[i]['Grade']}")
            print(f"Comment  : {results[i]['Comment']}")
            print("-" * 40)

            found = True
            break

    if not found:
        print("Student not found.")


# ----------------------------------------------------------
# Function to save results in a text file
# ----------------------------------------------------------

def save_results(names, marks_list, results):

    file_name = "results_sample.txt"

    with open(file_name, "w") as file:

        file.write("=" * 60 + "\n")
        file.write("STUDENT GRADE CALCULATOR RESULTS\n")
        file.write("=" * 60 + "\n\n")

        for i in range(len(names)):

            file.write(f"Name     : {names[i]}\n")
            file.write(f"Math     : {marks_list[i]['Math']}\n")
            file.write(f"Science  : {marks_list[i]['Science']}\n")
            file.write(f"English  : {marks_list[i]['English']}\n")
            file.write(f"Average  : {results[i]['Average']:.2f}\n")
            file.write(f"Grade    : {results[i]['Grade']}\n")
            file.write(f"Comment  : {results[i]['Comment']}\n")
            file.write("-" * 60 + "\n")

    print(f"\nResults saved successfully in '{file_name}'")


# ----------------------------------------------------------
# Main Function
# ----------------------------------------------------------

def main():

    print("=" * 60)
    print("        STUDENT GRADE CALCULATOR")
    print("=" * 60)

    names, marks_list, results = collect_student_data()

    display_results(names, marks_list, results)

    class_statistics(names, results)

    while True:

        print("\n")
        print("========== MENU ==========")
        print("1. Search Student")
        print("2. Save Results")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            search_student(names, marks_list, results)

        elif choice == "2":
            save_results(names, marks_list, results)

        elif choice == "3":
            print("\nThank you for using Student Grade Calculator.")
            break

        else:
            print("Invalid choice! Please try again.")


# ----------------------------------------------------------
# Program Starts Here
# ----------------------------------------------------------

if __name__ == "__main__":
    main()