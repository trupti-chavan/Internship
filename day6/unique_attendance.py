#4. Unique Student Attendance
#• Create two sets representing students attending classes on Monday and Tuesday.
#• Find students who attended both days.
#• Find students who attended only Monday.
#• Find students who attended only Tuesday.

def set_std():
    monday=set()
    n=int(input("Enter no. of students in set Monday: "))
    print("Enter students name in set: ")
    for num in range(n):
        num=str(input("students: "))
        monday.add(num)
    print(f"Student who attended only Monday... ")
    print(f"Students: {monday}")
    print('-'*80)

    tue=set()
    n=int(input("Enter no. of students in set Tuesday: "))
    print("Enter students name in set: ")
    for num in range(n):
        num=str(input("Students: "))
        tue.add(num)
    print(f"Student who attended only tuesday... ")
    print(f"Students: {tue}")
    print('-'*80)

    both_attendance=monday & tue
    print(f"Student who attend both Monday and Tuesday: {both_attendance}")
    print('-'*80)   
set_std()