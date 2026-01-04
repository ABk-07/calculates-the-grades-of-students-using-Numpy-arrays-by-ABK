import numpy as np   # Import the NumPy library

# Function to calculate grade based on percentage
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B+"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    else:
        return "F"

# Main program
if __name__ == "__main__":
    # Ask user for number of students and subjects
    num_students = int(input("Enter the number of students: "))
    num_subjects = int(input("Enter the number of subjects: "))

    # Create an empty NumPy array to store marks
    marks = np.zeros((num_students, num_subjects))

    # Ask user to enter marks for each student
    student_names = []
    for i in range(num_students):
        name = input(f"\nEnter name of student {i+1}: ")
        student_names.append(name)
        for j in range(num_subjects):
            marks[i][j] = float(input(f"Enter marks for {name} in subject {j+1}: "))

    # Calculate total marks for each student
    total_marks = np.sum(marks, axis=1)

    # Calculate percentage for each student
    percentages = (total_marks / (num_subjects * 100)) * 100

    # Display results in tabular format
    print("\n---------------------------------------------")
    print("Student Name | Total Marks | Percentage | Grade")
    print("---------------------------------------------")

    for i in range(num_students):
        grade = calculate_grade(percentages[i])
        print(f"{student_names[i]:12} | {total_marks[i]:11.2f} | {percentages[i]:9.2f}% | {grade}")
