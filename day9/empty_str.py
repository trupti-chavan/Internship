# Given a list of strings, use filter() to remove empty strings.

def empty_str():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=input("Enter the list: ")
        list1.append(num)
    print(f"Original str: {list1}")
    str1=lambda n: len(n)>0
    str2=list(filter(str1,list1))
    print(f"After removing empty string: {str2}")
empty_str()