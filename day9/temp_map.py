#Given a list of temperatures in Celsius, use map() to convert them into Fahrenheit.

def temp():
    list1=[]
    n=int(input("Enter the no. of elements: "))
    for num in range(n):
        num=int(input("Enter the list: "))
        list1.append(num)
    print(f"List: {list1}")
    fahrenheit1=lambda n: (n*1.8)+32
    fahrenheit2=list(map(fahrenheit1,list1))
    print(f"Temp in fahrenheit: {fahrenheit2}")
temp()    