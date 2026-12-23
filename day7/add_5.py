# Use map() to add 5 to every element in a list.

def add_5():
    list1=[1,2,3,4,5,6,7,8,9,10]
    print(f"Original list: {list1}")
    sum=lambda n:n+5
    res=list(map(sum,list1))
    print(f"List after adding 5: {res}")
add_5()