#Use map() to find the length of each string in a list of names.

def len_str():
    names=["Trupti","Tanvi","Maithili","Gayatri","Eshita"]
    print(f"Original list: {names}")
    length=lambda n: len(n)
    len_str1=list(map(length,names))
    print(f"String length: {len_str1}")
len_str()