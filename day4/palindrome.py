num = int(input("Enter a 4-digit number: "))
def pali_fun():           
    d1 = num // 1000         
    d2 = (num // 100) % 10    
    d3 = (num // 10) % 10     
    d4 = num % 10  
    rev=(d4 * 1000) + (d3 * 100) + (d2 * 10) + d1
    if num==rev:
        return print(f"{num} is Palindrome")
    else:
        return print(f"{num} is not Palindrome")
pali_fun()
