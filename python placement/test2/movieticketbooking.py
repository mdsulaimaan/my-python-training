age = int(input("Enter your age: "))

if age < 5:
    print("Free Ticket")
elif age <= 18:
    print("Ticket Price = ₹100")
else:
    print("Ticket Price = ₹200")