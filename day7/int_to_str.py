# Use map() to convert a list of integers into a list of strings

def int_to_str():
    list1=[1,2,3,4,5,6,7,8,9,10]
    str1=lambda n:str(n)
    str2=list(map(str1,list1))
    print(f"Original list: {list1}")
    print(f"List integer to string: {str2}")
    print(f"Type: {type(str2)}")
int_to_str()
