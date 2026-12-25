# Given a list of prices, use map() to increase each price by 10% .

def increase_price():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=int(input("Enter the list: "))
        list1.append(num)
    print(f"List: {list1}")
    price=lambda n: n+(n*0.10)
    res=list(map(price,list1))
    print(f"Increase(%10) on prices: {res}")
increase_price()