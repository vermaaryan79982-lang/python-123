students = []

# ---------- Student 1 ----------
student1 = {
    "id": input("Enter student1 id: "),
    "name": input("Enter student1 name: "),
    "qualification": {
        "degree": input("Enter student1 qualification: "),
        "year": input("Enter passing year: ")
    },
    "email": input("Enter student1 email: ")
}
students.append(student1)

# ---------- Student 2 ----------
student2 = {
    "id": input("Enter student2 id: "),
    "name": input("Enter student2 name: "),
    "qualification": {
        "degree": input("Enter student2 qualification: "),
        "year": input("Enter passing year: ")
    },
    "email": input("Enter student2 email: ")
}
students.append(student2)

# ---------- Student 3 ----------
student3 = {
    "id": input("Enter student3 id: "),
    "name": input("Enter student3 name: "),
    "qualification": {
        "degree": input("Enter student3 qualification: "),
        "year": input("Enter passing year: ")
    },
    "email": input("Enter student3 email: ")
}
students.append(student3)

# ---------- Search Student By ID ----------
search_id = input("\nEnter student id to search: ")

found = False

for student in students:
    if student["id"] == search_id:
        print("\n Student Found")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Degree:", student["qualification"]["degree"])
        print("Passing Year:", student["qualification"]["year"])
        print("Email:", student["email"])
        found = True
        break

if not found:
    print("\nStudent ID not found")