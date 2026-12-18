numbers = []
n = int(input("Enter how many numbers: "))
for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)
total = 0
for num in numbers:
    if num % 2 == 0:
        total = total + num
print("List:", numbers)
print("Sum of even numbers:", total)