#Given a list of numbers, use map() to return a list where each number is multiplied by 5.

def mul_by_5():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=int(input("Enter the list: "))
        list1.append(num)
    res_1=lambda n: n*5
    res_2=list(map(res_1,list1))
    print(f"Original list: {list1}")
    print(f"Multiplied result: {res_2}")
mul_by_5()