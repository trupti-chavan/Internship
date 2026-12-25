# Given a list of integers, use map() to convert all numbers into strings

def int_to_str():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=int(input("Enter the list: "))
        list1.append(num)
    str1=lambda n:str(n)
    str2=list(map(str1,list1))
    print(f"Original list: {list1}")
    print(f"List integer to string: {str2}")
    print(f"Type: {type(str2)}")
int_to_str()