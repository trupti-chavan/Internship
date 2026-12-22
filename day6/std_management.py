#3. Student Marks Management System
#• Store student names and their marks in a dictionary.
#• Add new students.
#• Search for a student.
#• Update marks.
#• Delete a student.
#• Display the topper.

def std_management():
   
    std = [
        {"name": "Trupti", "marks": 92.27},
        {"name": "Tanvi", "marks": 93.27},
        {"name": "Maithili", "marks": 94.27},
        {"name": "Gayatri", "marks": 95.27},
        {"name": "Eshita", "marks": 95.28}
    ]
    print("Initial records:", std)

    new_name = input("\nEnter new student name to add: ")
    new_marks = float(input("Enter marks: "))
    std.append({"name": new_name, "marks": new_marks})
    print("After adding:", std)

    search_name = input("\nEnter student name to search: ")
    found = False
    for student in std:
        if student["name"].lower() == search_name.lower():
            print(f"Found: {student['name']} - {student['marks']}")
            found = True
            break
    if not found:
        print("Student not found.")

    update_name = input("\nEnter student name to update marks: ")
    for student in std:
        if student["name"]== update_name:
            student["marks"] = float(input("Enter updated marks: "))
            print("After updating:", std)
            break
    else:
        print("Student not found.")

    delete_name = input("\nEnter student name to delete: ")
    for student in std:
        if student["name"].lower() == delete_name.lower():
            std.remove(student)
            print("After deleting:", std)
            break
    else:
        print("Student not found.")

    
    if std:
        topper = max(std, key=lambda s: s["marks"])
        print(f"Topper: {topper['name']} with {topper['marks']} marks")

std_management()
  