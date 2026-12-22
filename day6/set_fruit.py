#5. Create a set of fruits. Add three new fruits and remove two
#existing fruits.

def set_fruit():
    s1=set()
    n=int(input("Enter no. of element in set: "))
    print("Enter fruits name in set: ")
    for num in range(n):
        num=str(input("fruit: "))
        s1.add(num)
    print(f"Fruits: {s1}")
    print('-'*80)

    print("Add 3 fruits")
    for num in range(3):
        num=str(input("fruits: "))
        s1.add(num)
    print(f"After adding fruits: {s1}")
    print('-'*80)

    print("Remove 2 fruits")
    for num in range(2):
        num=str(input("fruits: "))
        s1.remove(num)
    print(f"After removing fruits: {s1}")
    print('-'*80)
set_fruit()