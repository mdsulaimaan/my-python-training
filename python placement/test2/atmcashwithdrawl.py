print("===== Welcome to ABC Bank ATM =====")

pin = int(input("Enter your 4-digit PIN: "))

if pin == 1234:

    balance = float(input("Enter your account balance: "))
    withdraw = float(input("Enter amount to withdraw: "))

    if withdraw <= 0:
        print("Invalid withdrawal amount.")

    elif withdraw > balance:
        print("Insufficient Balance.")

    else:
        balance = balance - withdraw

        print("\n----- Transaction Successful -----")
        print("Amount Withdrawn : ₹", withdraw)
        print("Remaining Balance: ₹", balance)
        print("Thank you for using ABC Bank ATM!")

else:
    print("Incorrect PIN. Access Denied.")