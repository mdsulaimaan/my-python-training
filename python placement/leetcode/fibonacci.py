n=int(input("Enter a number: "))
def fibonacci(n):
    a=0
    b=1
    for i in range(n):
        a,b=b,a+b
        print(a)
fibonacci(n)