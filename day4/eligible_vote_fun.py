age=int(input("Enter the Age: "))
print(f"Age: {age}")
def voting_fun():
    if age<=18:
        return print(f"The person is not eligible for voting...")
    else:
        return print(f"The person is eligible for voting...")
voting_fun()