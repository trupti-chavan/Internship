#8. Tuple Creation
#- Create a tuple containing 10 numbers.
#- Display the first and last elements.
#- Display the tuple in reverse order.
#- Find its length.

def tuple_creation():
    tp1=(11,22,33,44,55,66,77,88,99,10)
    print(f"Tuple contains 10 nos.: {tp1}")
    print('-'*80)
    v1,*v2,v3=tp1   #unpacking and packing
    print(f"1st element in tuple: {v1}")
    print(f"last element in tuple: {v3}")
    print('-'*80)

    print(f"Reversed tuple: {tp1[10::-1]}")
    print('-'*80)

    print(f"Length of Tuple: {len(tp1)}")
    print('-'*80)
tuple_creation()

