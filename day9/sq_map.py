#Given a list of integers, use map() to create a new list containing the square of each number.

def map_sq():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=int(input("Enter the list: "))
        list1.append(num)
    print(f"List: {list1}")
    sq=lambda n: n**2
    square=list(map(sq,list1))
    print(f"Original list: {list1}")
    print(f"Square of given list by using map(): {square}")
map_sq()