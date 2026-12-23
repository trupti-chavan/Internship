# Given a list of strings, use filter() to keep only strings with length greater than 4.

def str_len():
    list1=["tanmay","abc","abcd","abcde","abcdef"]
    print(f"Original list: {list1}")
    str1=lambda n: len(n)>4
    str2=list(filter(str1,list1))
    print(f"String greater than 4: {str2}")
str_len()