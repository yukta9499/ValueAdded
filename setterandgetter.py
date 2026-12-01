# # class Student:
# #     def __init__(self,name,age):
# #         self.__name = name
# #         self.age=age

# #     def get_name(self):
# #         return self.__name

# #     def set_name(self,name):
# #         self.__name=name

# # s1 = Student("Yukta",20)
# # print("Student Name : ",s1.get_name())
# # s1.set_name("Priya")
# # print("Updated Name : ",s1.get_name())


# #practice 2
# class Employee:
#     def __init__(self,name,salary):
#         self.__name=name
#         self.__salary=salary

#     def get_name(self):
#         return self.__name
#     def set_name(self,name):
#         self.__name=name

#     def get_salary(self):
#         return self.__salary

#     def set_salary(self,salary):
#         if salary>0:
#             self.__salary = salary
#         else:
#             print("Invalid Salary")

# e1 = Employee("Yukta",34000)
# print("Employee name :",e1.get_name())
# print("current salary:",e1.get_salary())
# e1.set_salary(50000)
# print("updated:",e1.get_salary())



# # # 3rd
# class Mobile:
#     def __init__ (self,brand,price):
#         self.__brand=brand
#         self.__price=price

#     def get_brand(self):
#         return self.__brand
    
#     def get_price(self):
#         return self.__price

#     def set_price(self,price):
#         if price>1000:
#             self.__price=price
#         else:
#             print("Price must be greater than 1000")

# m1 = Mobile("redmi",40000)

# print("Brand:",m1.get_brand())
# print("current_prize",m1.get_price())


# m1.set_price(60000)
# print("updated price:",m1.get_price())
# m1.set_price(500)

       


# #Q3
# class Product:
#     def __init__(self,p_name,stock):
#         self.__p_name = p_name
#         self.__stock = stock

#     def get_p_name(self):
#         return self.__p_name

#     def get_stock(self):
#         return self.__stock
#     def set_stock(self,stock):
#         if stock>=0:
#             self.__stock=stock
#         else:
#             print("Invalid stock qunatity")
# p1=Product("Laptop",20)
# print("product:",p1.get_p_name())

# print("Current stock:",p1.get_stock())
# p1.set_stock(35)
# print('updated stock:',p1.get_stock())


class Library:
    def __init__(self,book,copies):
        self.__book = book
        self.__copies = copies

    def get_book(self):
        return self.__book

    def get_copies(self):
        return self.__copies
    def set_copies(self,copies):
        if copies >=0:
            self.__copies = copies
        else:
            print("invalid copies")

b1 = Library("Python",10)
print("book:",b1.get_book())
print("current:",b1.get_copies())
b1.set_copies(40)
print("updated copies:",b1.get_copies())
b1.set_copies(-1)
