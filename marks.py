subject1=int(input("Enter marks for subject 1: "))
subject2=int(input("Enter marks for subject 2: "))
subject3=int(input("Enter marks for subject 3: "))  
total_marks=subject1+subject2+subject3
percentage=(total_marks/300)*100
print("Total Marks:", total_marks)
print("Percentage:", percentage)    
if percentage>=90:
    print("Grade: A")   
elif percentage>=80:
    print("Grade: B")   
elif percentage>=70:
    print("Grade: C")
elif percentage>=60:
    print("Grade: D")   
elif percentage>=50:
    print("Grade: E")
else:
    print("Grade: F")   
print("-------------------------")
print("Thank you for using the marks calculator!")