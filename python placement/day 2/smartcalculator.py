#smart calculator using conditional statements 
a=float(input("Enter first number: "))
b=float(input("Enter second number: "))
operation=input("enter the operation(+,-,*,/)")
if operation=='+':
    print("the sum id:",a+b)
elif operation=='-':
    print("the differnce is:",a-b)
elif operation=='*':
    print("the product is:",a*b)
elif operation=='/':
    print("the divide is:",a/b)
else:
    print("invalid operation")
#this is a simple calculator which can perform basic operations like addition ,subtraction ,multiplication and division based on user input
