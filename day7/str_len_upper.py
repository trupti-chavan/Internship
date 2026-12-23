# From a list of strings, use filter() to select strings longer than 3 characters, then use map() to convert them to uppercase.

def str_len_upper():
    str1=["abc","abcd","abcde","ab","xyza"]
    print(f"Original list: {str1}")
    len1=lambda n: len(n)>3
    res1=list(filter(len1,str1))
    print(f"Lenth greater than 3: {res1}")
    upper1=lambda n: n.upper()
    res2=list(map(upper1,res1))
    print(f"Upper case: {res2}")
str_len_upper()