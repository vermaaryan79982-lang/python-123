students = []

user_choice = int(input("How many students data do you want to enter (1 to 5): "))

if user_choice < 1:
    print("Please enter student between 1 to 5")
elif user_choice > 5:
    print("Maximum 5 students allowed")
else:
    for i in range(1, user_choice + 1):
        print(f"\nEnter details of student {i}")

        name = input("Enter student name: ")
        sid = int(input("Enter student id: "))
        address = input("Enter student address: ")

        student_data = {
            "name": name,
            "id": sid,
            "address": address
        }

        students.append(student_data)

    print("\n Student Data Entered Successfully\n")


    print(" All Students Data:")
    for s in students:
        print(s)


    search_id = int(input("\nEnter student ID to view details: "))

    found = False
    for s in students:
        if s["id"] == search_id:
            print("\n Student Found")
            print("Name    :", s["name"])
            print("ID      :", s["id"])
            print("Address :", s["address"])
            found = True
            break

    if not found:
        print(" Student ID not found")