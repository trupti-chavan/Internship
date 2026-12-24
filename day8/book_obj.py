#Create a class Book with title and author.
#Add a method to display book details.

class Book:
    def __init__(self):
        pass

    def input_details(self):
        self.title=str(input("Enter the title: "))
        self.author=str(input("Enter the author: "))

    def print_details(self):
        print("Book Details...")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")

b1=Book()
b1.input_details()
b1.print_details()