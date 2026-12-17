str1 = str(input("Enter the string : "))
def vowels_fun(str1): 
    count= 0
    for str1 in str1:
        if str1 in "AEIOUaeiou":
           count +=1
    return count
        
print(f"number of vowels is : ", vowels_fun (str1) )