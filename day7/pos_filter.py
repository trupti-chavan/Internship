# Use filter() to extract positive numbers from a list.

def pos():
    list1=[-4,-3,-2,-1,0,1,2,3,4,5]
    print(f"Original list: {list1}")
    pos=lambda n: n>0
    res=list(filter(pos,list1))
    print(f"Positive nos. from list: {res}")
pos()