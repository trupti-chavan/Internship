Marks=float(input("Enter Marks: "))

print(f"Average: {Marks}")

def grade_fun(Marks):
    if Marks>=90:
        return print(f"Grade= A")
    elif Marks>=75:
        return print(f"Grade= B")
    elif Marks>=50:
        return print(f"Grade= C")
    else:
        print(f"Grade= F")
grade_fun(Marks)