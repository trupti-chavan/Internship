# Given a list of numbers, use filter() to select numbers greater than 10, then use map() to double them.

def greater_double():
    list1=[6,7,8,9,10,11,12,13,14,15,16]
    print(f"Original list: {list1}")
    greater=lambda n: n>10
    res1=list(filter(greater,list1))
    print(f"Greate than 10 in list: {res1}")
    double=lambda n: n*2
    res2=list(map(double,res1))
    print(f"Double the greater value: {res2} ")
greater_double()