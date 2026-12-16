sub1=float(input("Enter sub1: "))
sub2=float(input("Enter sub2: "))
sub3=float(input("Enter sub3: "))
avg= (sub1 + sub2 + sub3)/3
print(f"Average: {avg}")
if avg>=90 and avg<=100:
    print(f"Grade= A")
elif avg>=80:
    print(f"Grade= B")
elif avg>=70:
    print(f"Grade= C")
elif avg>=60:
    print(f"Grade= D")
else:
    print(f"Grade= Fail")