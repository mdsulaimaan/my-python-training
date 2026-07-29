# Store 10 numbers in a file
file = open("numbers.txt", "w")

for i in range(10):
    num = input("Enter a number: ")
    file.write(num + "\n")

file.close()

# Read numbers and find sum
file = open("numbers.txt", "r")

sum = 0
for line in file:
    sum = sum + int(line)

file.close()

print("Sum =", sum)