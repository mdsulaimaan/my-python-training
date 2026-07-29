user=int(input("Enter a number: "))
#to count the number of digits in an integer input
count=0
while user!=0:
    user=user//10
    count+=1
print("The number of digits in the given input is:",count)