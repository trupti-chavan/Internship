# Use filter() to remove empty strings from a list.

def empty_str():
    list1=["","trupti","","tanvi","maithili"]
    print(f"Original str: {list1}")
    str1=lambda n: len(n)>0
    str2=list(filter(str1,list1))
    print(f"After removing empty string: {str2}")
empty_str()