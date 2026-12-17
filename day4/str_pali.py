name = str(input("Enter the string : "))
def pali_fun(str1):           
    
    
    if str1== str1[::-1]:
        return print(f"{str1} is Palindrome")
    else:
         return print(f"{str1} is not Palindrome")
pali_fun(name)