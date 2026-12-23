# Use map() to calculate the cube of each number in a list.

def cube():
    list1=[1,2,3,4,5,6,7,8,9,10]
    print(f"Original list: {list1}")
    cube=lambda n: n**3
    cube_res=list(map(cube,list1))
    print(f"Cube of list: {cube_res}")
cube()