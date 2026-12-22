# 10.Create a tuple of 15 numbers and display only the even numbers.

def tuple_even():
    tp1=(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15)
    print(f"Tuple: {tp1}")
    print('-'*80)

    for i in range(15):
        i+=1
        if i%2==0:
            print(f"Even no. in tuple: {i}")
    print('-'*80)
tuple_even()