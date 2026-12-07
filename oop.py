
import math


# Parent Class
class GeometricShape:

    def area(self):
        pass

    def perimeter(self):
        pass

    def display(self):
        pass


# Child Class 1: Circle
class Circle(GeometricShape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

    def perimeter(self):
        return 2 * 3.14 * self.radius

    def display(self):
        print("Shape: Circle")
        print("Radius:", self.radius)
        print("Area:", self.area())
        print("Perimeter:", self.perimeter())


# Child Class 2: Rectangle
class Rectangle(GeometricShape):

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)

    def display(self):
        print("Shape: Rectangle")
        print("Length:", self.length)
        print("Width:", self.width)
        print("Area:", self.area())
        print("Perimeter:", self.perimeter())


# Child Class 3: Triangle
class Triangle(GeometricShape):

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        s = self.perimeter() / 2
        return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5

    def perimeter(self):
        return self.a + self.b + self.c

    def display(self):
        print("Shape: Triangle")
        print("Sides:", self.a, self.b, self.c)
        print("Area:", self.area())
        print("Perimeter:", self.perimeter())


# Main Program
circle = Circle(5)
rectangle = Rectangle(6, 4)
triangle = Triangle(3, 4, 5)

print("----- Geometric Shapes -----")

circle.display()

print("----------------------------")

rectangle.display()

print("----------------------------")

triangle.display()
