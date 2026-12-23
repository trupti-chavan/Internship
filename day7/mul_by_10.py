# Use map() to multiply each element of a list by 10.

def mul_by_10():
    list1=[1,2,3,4,5,6,7,8,9,10]
    res_1=lambda n: n*10
    res_2=list(map(res_1,list1))
    print(f"Original list: {list1}")
    print(f"Multiplied result: {res_2}")
mul_by_10()