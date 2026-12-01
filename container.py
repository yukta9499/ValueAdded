# class Student:
#     def __init__(self,name):
#         self.name = name
# class School:
#     def __init__(self):
#         self.students = []
#     def add(self,b):
#         self.students.append(b)
#     def show_students(self):
#         for i in self.students:
#             print(i.name)

# b = input("enter a name:")
# c = input("enter a name:")
# s1 = Student(b)
# s2 = Student(c)
# school = School()
# school.add(s1)
# school.add(s2)
# print("students in school:")
# school.show_students()

#library
class book:
    def __init__(self,title,author):
        self.title = title
        self.author = author
class Library:
    def __init__(self):
        self.books = []
    def add(self,b):
        self.books.append(b)
    def show_books(self):
        for i in self.books:
            print(i.title,"by",i.author)

a = input("enter a book : ")
c = input("author:")
b = input("enter a book:")
d = input("author:")
b1 = book(a,c)
b2 = book(b,d)
books = Library()
books.add(b1)
books.add(b2)
print("Books in lib:")
books.show_books()