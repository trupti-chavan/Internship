# Use filter() to create a list of even numbers from a given list.

def even():
    list1=[1,2,3,4,5,6,7,8,9,10]
    print(f"Original List: {list1}")
    even=lambda n: n%2==0
    res=list(filter(even,list1))
    print(f"Even nos from list: {res}")
even()