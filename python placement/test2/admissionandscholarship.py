marks = int(input("Enter marks: "))
income = float(input("Enter annual family income: "))

if marks >= 80:
    print("Admission Granted")

    if income < 300000:
        print("Scholarship Approved")
    else:
        print("No Scholarship")

else:
    print("Admission Rejected")