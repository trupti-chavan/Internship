#Given a list of integers, use map() to create a new list containing the cube of each number.
def map_cube():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=int(input("Enter the list: "))
        list1.append(num)
    print(f"List: {list1}")
    cube=lambda n: n**3
    res=list(map(cube,list1))
    print(f"Original list: {list1}")
    print(f"Square of given list by using map(): {res}")
map_cube()