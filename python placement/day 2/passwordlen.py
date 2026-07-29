#password strength checker
password=input("enter your password: ")
length=len(password)
if length<6:
    print("weak password")
elif length>=6 and length<=10:
    print("moderate password")
else:
    print("strong password")
#this is a password strength checker program which checks the length of the password entered by the user
# if length is less than 6 then it is weak password 
# if length is between 6 to 10 then it is moderate password
# if length is greater than 10 then it is strong password