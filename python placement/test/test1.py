# # print(2**3**2)
# x=bool("False")
# print(x)




# num=int(input("Enter a number: "))
# if num%3==0 and num%5==0:
#     print("AlphaBeta")  
# elif num%3==0:
#     print("Alpha")
# elif num%5==0:
#     print("Beta")
# else:
#     sum=0
#     temp=num
#     while temp>0:
#         digits=temp%10
#         sum=sum+digits
#         temp=temp//10
#         print("the sum of all the digits is:",sum)



# for i in range(1,5,2):
#     print(i,end=" ")

# x=0
# if x:
#     print("yes")
# else:
#     print("no")

# print(True + True + False)
# 

# for i in range(3):
#     if i ==1:
#         break
#     print(i)


# a=5
# b=10
# print(a>b or a<b and a==5)



# for i in range(3):
#     pass
# print(i)

# Reverse the number using a loop 
 
#  If the reversed number is greater than original, print "UP" 
 
#  If smaller, print "DOWN" 
 
#  If equal, print "PALINDROME
# num=int(input("Enter a number: "))
# given_num=num
# reversed_num=0
# while num>0:
#     digit=num%10
#     reversed_num=reversed_num*10+digit
#     num=num//10
# if reversed_num>given_num:
#     print("UP")
# elif reversed_num<given_num:
#     print("DOWN")
# else:
#     print("PALINDROME")

# print(10//3)


#Input a positive integer n. Using a loop, count how many numbers from 1 to n satisfy all the following: 
 
#  Number is even 
 
#  Number is not divisible by 4 
 
#  Number leaves remainder 1 when divided by 3 
# n=int(input("Enter a positive integer: "))
# count=0
# for i in range(1,n+1):
#     if i%4!=0 and i%2==0 and i%3==1:
#         count+=1
# print("The count of numbers is:",count)

# a=5
# b=2.0
# print(type(a+b))


# x=5
# while x:
#     print(x)
# #     x-=2
# x=10
# if x>5:
#     print("Hello")
# if x>8:
    # print("world")
# if 5>3:
#     if 2>1:
#         print("A")
#     else:
#         print("B")
# else:
#     print("C")    

#Input an integer n. Print numbers from 1 to n, but: 
 
#  If number is divisible by 4, skip it 
 
#  If number is divisible by 6, stop the loop 
 
#  If number is divisible by both 2 and 3, print "X" 
 
#  Otherwise, print the number

# n=int(input("Enter an integer: "))
# for i in range(1,n+1):
#     if i%4==0:
#         continue
#     elif i%6==0:
#         break
#     elif i%2==0 and i%3==0:
#         print("X")
#     else:
#         print(i)


n=int(input("Enter a positive integer: "))
count=0
for i in range(1,n+1):
    if i%4!=0 and i%2==0 and i%3==1:
        count+=1
print("The count of numbers is:", count)