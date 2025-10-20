# Meal Card Program
student_name = input("Enter student name: ")
student_id = input("Enter student ID: ")
meal_plan = input("Enter meal plan (Basic/Standard/Premium): ")
term_fee = 25000
paid_fee = int(input("Enter amount paid towards term fee: "))
balance_fee = term_fee - paid_fee
if balance_fee >10000:
    print("Balance fee is high, please clear it soon.")
elif 5000 <= balance_fee <= 10000:
    print("Balance fee is moderate, please plan to clear it.")
else:
    print("Balance fee is low, thank you for your prompt payment.")
print("\n--- Meal Card Details ---")
print(f"Student Name: {student_name}")
print(f"ID: {student_id}")
print(f"Meal Plan: {meal_plan}")
print(f"Balance Fee: {balance_fee}")    
print("-------------------------")
print("Thank you for using the meal card system!")
