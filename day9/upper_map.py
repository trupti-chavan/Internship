# Given a list of strings, use map() to convert all strings to uppercase.

def str_upper():
    str1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=input("Enter the list: ")
        str1.append(num)
    print(f"Original list: {str1}")
    upper=lambda n: n.upper()
    upper_case=list(map(upper,str1))
    print(f"List in upper case: {upper_case}")
str_upper()