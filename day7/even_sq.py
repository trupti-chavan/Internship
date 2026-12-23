# From a list of numbers, use filter() to select even numbers, then use map() to square them.

def even_sq():
    list1=[1,2,3,4,5,6,7,8,9,10]
    print(f"Original list: {list1}")
    even=lambda n:n%2==0
    res1=list(filter(even,list1))
    print(f"Even nos: {res1}")
    sq=lambda n: n**2
    res2=list(map(sq,res1))
    print(f"Square of even nos: {res2}")
even_sq()