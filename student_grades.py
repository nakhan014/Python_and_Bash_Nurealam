students = {
    "Noor": "A",
    "Aman": "B",
    "Amir": "C",
    "Pooja" : "D"
}

while True:
    print("1. Add a new student and grade")
    print("2. Update an existing student's grade.")
    print("3. Print all student grades.")
    print("4. Exit")

    choice = input("Enter Your choice: ")

    if choice == "1":
        name = input("Enter student Name:")

        if name in students:
            print("Student Already exists")

        else:
                grade = input("Enter a Grade:").upper()
                students[name] = grade
                print("Student Added Successfully")
    elif choice == "2":
         name = input("Enter student Name:")
         if name in students:
            grade = input("Enter a new Grade:").upper()
            students[name] = grade
            print("Grade updated successfully")
         else:
              print("Student not found")
    elif choice == "3":
        for name, grade in students.items():
             print(name, ":", grade)
       
    elif choice == "4":
        print("programme Closed")
        break


    else:
        print("Invalid Choice")