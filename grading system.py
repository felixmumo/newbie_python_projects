# Student Grading System - TechBright College
# Author: Felix Mumo
# Date: November/December 2024

print("=== TechBright College Student Grading System ===\n")

# Prompt user for details
student_id = input("Enter Student ID: ")
name = input("Enter Name: ")
course = input("Enter Course Name: ")

# Validate marks input
while True:
    try:
        marks = float(input("Enter Marks Scored (0 - 100): "))
        if 0 <= marks <= 100:
            break
        else:
            print("Invalid input! Marks should be between 0 and 100.")
    except ValueError:
        print("Please enter a valid number for marks.")

# Determine grade and remarks without using a function
if 80 <= marks <= 100:
    grade = "A"
    remarks = "Excellent"
elif 70 <= marks <= 79:
    grade = "B"
    remarks = "Very Good"
elif 60 <= marks <= 69:
    grade = "C"
    remarks = "Good"
elif 50 <= marks <= 59:
    grade = "D"
    remarks = "Fair"
else:
    grade = "E"
    remarks = "Fail"

# Display results
print("\n--- STUDENT REPORT ---")
print("Student ID:", student_id)
print("Name:", name)
print("Course:", course)
print("Marks:", marks)
print("Grade:", grade)
print("Remarks:", remarks)
print("------------------------")
print("✅ Report generated successfully!")