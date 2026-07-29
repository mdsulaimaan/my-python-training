a=int(input("Enter the mark1: "))
b=int(input("Enter the mark2: "))
c=int(input("Enter the mark3: "))
d=int(input("Enter the mark4: "))
e=int(input("Enter the mark5: "))
total = a + b + c + d + e
average = total / 5
percentage = (total / 500) * 100
print("Total marks:", total)
print("Average marks:", average)
print("Percentage:", percentage, "%")
if percentage >= 90:
    print("Grade: O")
elif percentage >= 80:
    print("Grade: A+")
elif percentage >= 70:
    print("Grade: A")
elif percentage >= 60:
    print("Grade: B+")
elif percentage >= 50:
    print("Grade: B")
else:
    print("Grade: Fail")