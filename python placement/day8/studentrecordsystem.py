while True:
    print("1. Add Student")
    print("2. Display Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        age = input("Enter Age: ")

        file = open("student3.txt", "a")
        file.write(name + " " + age + "\n")
        file.close()

    elif choice == "2":
        file = open("student.txt", "r")
        print(file.read())
        file.close()

    elif choice == "3":
        break