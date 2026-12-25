# Given a list of names, use map() to return the length of each name.

def len_str():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=input("Enter the list: ")
        list1.append(num)
    print(f"List: {list1}")
    length=lambda n: len(n)
    len_str1=list(map(length,list1))
    print(f"String length: {len_str1}")
len_str()