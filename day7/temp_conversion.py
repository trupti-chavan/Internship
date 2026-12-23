#Given a list of temperatures in Celsius, use map() to convert them to Fahrenheit.
#Formula: F = (C × 9/5) + 32

def temp():
    list1=[1,2,3,4,5,6,7,8,9,10]
    fahrenheit1=lambda n: (n*1.8)+32
    fahrenheit2=list(map(fahrenheit1,list1))
    print(f"Original list: {list1}")
    print(f"Temp in fahrenheit: {fahrenheit2}")
temp()    