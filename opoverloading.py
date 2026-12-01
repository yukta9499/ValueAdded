class bank:
    def __init__(self,balance):
        self.balance =balance

    def __add__(self,other):
        return self.balance + other.balance

b1=bank(50000)
b2=bank(40000)
a = b1+b2
print("Total balance:",a)


# class stud:
#     def __init__(self,marks):
#         self.marks=marks
#     def __add__(self,other):
#         return self.marks + other.marks

# s1= stud(56)
# s2=stud(34)
# a = s1+s2

# print(a)



class Student:
    def __init__(self,name,marks):
        self.name= name
        self.marks=marks
    def __add__(self,other):
        return self.marks + other.marks
    def __gt__(self,other):
        return self.marks > other.marks

y =input("Enter your name")
z= int(input("Enter marks:"))

p =input("Enter your name")
q= int(input("Enter marks:"))

s1 = Student(y,z)
s2 = Student(p,q)
# s1 = Student("yukta",89)
# s2=Student("sanika",67)
print(s1>s2)


