#Create a class Counter with a value starting at 0.
#Add methods to:
#increment
#decrement
#display value

class Counter:
    def __inti__(self):
        pass

    def display_count(self):
        self.n=int(input("Enter the value to increment: "))

        for self.i in range(self.n):
            self.i+=1
            print(f"Increament value: {self.i}")
        print('-'*50)
        self.n1=int(input("Enter the value to deacrement: "))
        for self.j in range(self.n1):
            self.i-=1
            print(f"Decreament value: {self.i}")
        print('-'*50)

c1=Counter()
c1.display_count()




