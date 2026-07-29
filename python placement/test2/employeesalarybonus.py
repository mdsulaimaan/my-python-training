salary = float(input("Enter salary: "))
experience = int(input("Enter years of experience: "))

if experience >= 5:
    bonus = salary * 0.10
else:
    bonus = salary * 0.05

print("Bonus =", bonus)
print("Total Salary =", salary + bonus)