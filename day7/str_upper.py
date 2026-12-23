# Use map() to convert a list of strings to uppercase

def str_upper():
    str1=["trupti","tanvi","maithili","gayatri","eshita","sanskruti"]
    print(f"Original list: {str1}")
    upper=lambda n: n.upper()
    upper_case=list(map(upper,str1))
    print(f"List in upper case: {upper_case}")
str_upper()