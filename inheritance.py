"""
In this program we will learn about Inheritance in python 
Inheritance is a way to create a new class that is based on an existing class. 
The new class inherits the attributes and methods of the existing class,
 allowing you to reuse code and create more specialized classes.
"""

#Inheritance concept  using the quadrilateral

class QuadriLateral:
    def __init__(self,a,b,c,d):
        self.side1 = a
        self.side2 = b
        self.side3 = c
        self.side4 = d
    def perimeter(self):
        p = self.side1 + self.side2 + self.side3 + self.side4 
        print("perimeter = " , p)

q1 = QuadriLateral(7,5,6,4)
q1.perimeter()

class reactangle(QuadriLateral):
    def __init__(self, a,b):
        super().__init__(a,b,a,b)
r1= reactangle(10,20)
r1.perimeter()