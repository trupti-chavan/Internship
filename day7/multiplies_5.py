# Given a list of numbers, use filter() to keep only multiples of 5.

def mul_by5():
    list1=[1,2,3,4,5,6,7,8,9,10]
    print(f"Original list: {list1}")
    mul=lambda n: n%5==0
    res=list(filter(mul,list1))
    print(f"Values Multiplies by 6: {res}")
mul_by5()