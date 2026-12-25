# From a list of numbers, use filter() to select numbers greater than 10, then use map() to double them.

def greater_double():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=int(input("Enter the list: "))
        list1.append(num)
    print(f"Original list: {list1}")
    greater=lambda n: n>10
    res1=list(filter(greater,list1))
    print(f"Greate than 10 in list: {res1}")
    double=lambda n: n*2
    res2=list(map(double,res1))
    print(f"Double the greater value: {res2} ")
greater_double()