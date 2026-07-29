attendence=int(input("enter your attendence percentage: "))
mediacal_certificate=input("do you have mediacal certificate True/False: ")
if attendence>=75:
    print("you are eligible to write exam")
else:
    if mediacal_certificate=="True":
        print("you are eligible to write exam ")
    else:
        print("you are not eligible to write exam")