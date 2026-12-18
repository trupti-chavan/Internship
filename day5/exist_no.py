def exist():
    list1= []
    found=False
    n=int(input("Enter how many elements in the list: "))
    for i in range(n):
        num=int(input("Enter the no in list: "))
        list1.append(num)
    print(f"List= {list1}")
    number=int(input("Enter the no to find: "))
    for num in list1:
        if num==number:
            found=True
            break
    if (found):
        print(f"Given no. exist in list")
    
    else:
        print(f"Given no. not exist in list")
        
exist()