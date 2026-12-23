# Use filter() to extract numbers greater than 50 from a list.

def greater():
    list1=[10,20,30,40,50,60,70,80,90,100]
    print(f"Original List: {list1}")
    gtr=lambda n: n>50
    res=list(filter(gtr,list1))
    print(f"Greater nos than 50 from list: {res}")
greater()