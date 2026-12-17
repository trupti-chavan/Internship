name=str(input("Enter Name: "))
marks=int(input("Enter marks: "))

def std_result(name,marks):
   
    print(f"Name: {name}")
    print(f"Marks: {marks}")
    if marks>=40:
        print(f"PASS")
    else:
        print(f"FAIL")
std_result(name,marks)
