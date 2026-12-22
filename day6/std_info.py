#1. Student Information
#• Create a dictionary containing a student's name, age, roll
#number, and marks.
#• Display all the details.
#• Update the student's marks.
#• Add a new key called grade.

def std_info():
    student={
        "Name": "Trupti",
        "Age": 19,
        "Roll_no": 75,
        "Marks": 92.27
    }
    print("Student information:  ")  
    for key in student.items():
        print(f"{key}")
    print('-'*80)

    print("After updating marks: ")
    student['Marks']= 94
    for key in student.items():
        print(f"{key}")
    print('-'*80)

    print("After adding Grade: ")
    student['grade']= 'A'
    for key in student.items():
        print(f"{key}")
    print('-'*80)
std_info()