#now just making the marks private by adding __ double underscore before marks
class Student:
    def __init__(self,name,rollno,marks):
        self.name = name
        self.rollno=rollno
        self.__marks = marks

    def display(self):
        print("name:",self.name)
        print("rollno:",self.rollno)
        print("marks:",self.marks)

s1=Student("yukta",101,76)
s1.display()


#to take input
# name =input("enter name:")
# roll = input("Enter roll:")
# marks = input("Enter marsk:")
# s1=Student(name,roll,marks)
# s1.display()

#by taking user input
arr = []
for i in range(7):
    name =input("enter name:")
    roll = input("Enter roll:")
    marks = input("Enter marsk:")
    s1=Student(name,roll,marks)
    arr.append(s1)

for i in arr:
    i.display()
