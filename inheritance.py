# class Animal:
#     def __init__(self,name):
#         self.name= name

#     def eat(self):
#         print("animal is eating")
# class Dog(Animal):
#     def __init__(self,name,breed):
#         super().__init__(name)
#         self.breed = breed

#     def display(self):
#         print("Name:",self.name)
#         print("breed:",self.breed)

# name = input("name:")
# breed = input("breed:")
# d1 = Dog(name,breed)
# d1.display()
# d1.eat()


class Mobile:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
    

class smartphone(Mobile):
    def __init__(self,brand,price,camera):
        super().__init__(brand,price)
        self.camera= camera

    def display_mobile(self):
            print(self.brand)
            print(self.price)
            print(self.camera)
brand  = input("brand:")
price = int(input("Price:"))
camera = input("camera:")

s1 =smartphone(brand,price,camera)
s1.display_mobile()
