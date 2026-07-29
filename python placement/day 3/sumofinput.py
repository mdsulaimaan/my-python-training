#sum of input 
user = int(input("Enter a number: "))
sum=0
while user>0:
    digit=user%10
    sum=sum+digit
    user=user//10
print("The sum of the digits is:",sum)
