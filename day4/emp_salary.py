salary=float(input("Enter the Salary: "))

def cal_salary():
    HRA=0.20*salary
    DA=0.10*salary
    gross_sal=salary+HRA+DA
    print(f"Basic Salary: {salary}")
    print(f"Gross Salary: {gross_sal}")

    if gross_sal>=50000:
        bonus=salary*0.05
    else:
        bonus=salary*0.02
    final=gross_sal + bonus
    print(f"Bonus: {bonus}")
    print(f"Final Salary: {final}")
cal_salary()
