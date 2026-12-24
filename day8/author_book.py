#Create a class Author with name.
#Create a class Book that has an Author object.
#Display book and author details.

class Author:
    def __init__(self):
        pass

    def input_author(self):
        self.a_name=str(input("Enter the AUthor name: "))

    def display_author(self):
        print(f"Author name: {self.a_name}")

class Book:
    def __init__(self):
        self.a=Author()

    def input_book(self):
        self.b_name=str(input("Enter book name: "))
        self.a.input_author()

    def display_book(self):
        print(f"Book name: {self.b_name}")
        self.a.display_author()

b1=Book()
b1.input_book()
b1.display_book()