#leapyear
a=int(input("Enter a year: "))
print((a%4==0 and a%100!=0) or (a%400==0))

