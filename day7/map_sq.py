# Use map() to create a new list containing the square of each number from a given list.

def map_sq():
    list1=[1,2,3,4,5,6,7,8,9,10]
    sq=lambda n: n**2
    square=list(map(sq,list1))
    print(f"Original list: {list1}")
    print(f"Square of given list by using map(): {square}")
map_sq()