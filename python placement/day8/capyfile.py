# Get input from user
text = input("Enter some text: ")

# Write to first file
file1 = open("file1.txt", "w")
file1.write(text)
file1.close()

# Read from first file
file1 = open("file1.txt", "r")
data = file1.read()
file1.close()

# Copy to second file
file2 = open("file2.txt", "w")
file2.write(data)
file2.close()

# Display copied content
print("Copied Content:", data)