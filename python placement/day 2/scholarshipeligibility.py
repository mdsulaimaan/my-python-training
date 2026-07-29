#scholarship eligibility based on marks and income and sports quota
marks=int(input("enter your marks: "))  
income=int(input("enter your family income in lakhs: "))
sports_quota=input("do you have sports quota True/False: ")
if marks>=85 and income<=300000 or sports_quota=="True":
    print("you are eligible for scholarship ")
else:
    print("you are not eligible for scholarship")
#this is a scholarship eligibility program which checks the marks ,family income and sports quota of the student
# if marks are greater than or equal to 85 and family income is less than or equal
# to 3 lakhs or if the student has sports quota then he/she is eligible for scholarship
