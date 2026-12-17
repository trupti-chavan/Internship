year=int(input("Enter Year: "))

def leap_fun(year):
    if (year%4==0 and year%100!=0):
        return print(f"{year} is leap year...")
    else:
        return print(f"{year} is not leap year...")
leap_fun(year)