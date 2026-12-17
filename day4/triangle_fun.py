s1=int(input("Enter angle 1: "))
s2=int(input("Enter angle 2: "))
s3=int(input("Enter angle 3: "))

def triangle_fun():
    if s1+s2>s3 and s1+s3>s2 and s2+s1>s3:
        return print("valid Triangle...")
    else:
        return print("Invalid Triangle...")
triangle_fun()
