class Maths:
    @staticmethod
    def sq(x):
        return  x*x

x = int(input("Enter a number:"))
result = Maths.sq(x)
print("Square:",result)

class number:
    @staticmethod
    def cube(y):
        return y*y*y
y= int(input("Enter a number:"))
cube = number.cube(y)
print(cube)