#7.Create a set containing the squares of numbers from 1 to 10.

def set_sq():
    s1=set()
    i=0
    for i in range(10):
        i+=1
        i=i**2
        s1.add(i)
    print(f"Square from 1 to 10: {s1}")
set_sq()