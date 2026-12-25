# From a list of strings, use filter() to select strings longer than 3 characters, then use map() to convert them to lowercase.

def str_len():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=input("Enter the list: ")
        list1.append(num)
    print(f"Original list: {list1}")
    str1=lambda n: len(n)>3
    str2=list(filter(str1,list1))
    print(f"String greater than 3: {str2}")
    str3=lambda n: n.lower()
    lower=list(map(str3,str2))
    print(f"String in lower case(greater than 3): {lower}")
str_len()