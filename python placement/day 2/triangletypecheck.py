#triangle type checker
a=int(input("enter the 1 st side value"))
b=int(input("enter the 2 nd side value"))
c=int(input("enter the 3 rd side value"))
if a+b>c and b+c>a and a+c>b:
    print("it is a triangle")
    if a==b==c:
       print("equilateral")
    elif a==b or b==c or c==a:
       print("isosceles")
    elif a!=b!=c:
     print("scalene")
else:
   print("not a triangle")



#it is a triangle checking program in which we have to get 3 inputs..if 3 inputs are equal then it is equivales ..
#  if 2 are equal then isosceles..if all differ then scales 
#to check it is a triangle ..we have to satify if any two sides are added it should be greater than 3 rd side

   