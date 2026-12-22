#6.Create a set of even numbers from 1 to 20 using a loop.

def set_even():
    s1=set()
    i=0
    for i in range(20):
        i+=1
        if i%2==0:
            s1.add(i)
    print(f"Even: {s1}")
set_even()