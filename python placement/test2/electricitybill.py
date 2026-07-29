units = int(input("Enter electricity units: "))

if units <= 100:
    bill =0
elif units <= 200:
    bill = units * 2
else:
    bill = units * 4

print("Electricity Bill =", bill)