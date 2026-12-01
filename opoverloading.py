# class bank:
#     def __init__(self,balance):
#         self.balance =balance

#     def __add__(self,other):
#         return self.balance + other.balance

# b1=bank(50000)
# b2=bank(40000)
# a = b1+b2
# print("Total balance:",a)


class stud:
    def __init__(self,marks):
        self.marks=marks
    def __add__(self,other):
        return self.marks + other.marks

s1= stud(56)
s2=stud(34)
a = s1+s2
print(a)