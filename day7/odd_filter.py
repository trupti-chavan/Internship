# Use filter() to create a list of odd numbers from a given list.

def odd():
    list1=[1,2,3,4,5,6,7,8,9,10]
    print(f"Original List: {list1}")
    odd=lambda n: n%2==1
    res=list(filter(odd,list1))
    print(f"Odd nos from list: {res}")
odd()