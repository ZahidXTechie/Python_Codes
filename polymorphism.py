"""
Vehicle Management & Polymorphism Demonstration
This program demonstrates key Object-Oriented Programming (OOP) concepts in Python:
1. Encapsulation & Validation (@property): Uses a getter and setter on the Car
class to validate that the model year does not exceed 2026.
2. Inheritance & Method Overriding: Defines an Electric_Car subclass that
inherits from Car and overrides the start() method.
3. super() Usage: Extends the parent class's __init__ and start() behavior
rather than rewriting it from scratch.
4. Polymorphism: Allows different vehicle objects (Car and Electric_Car) to
be interacted with through a unified start() interface.
5. Exception Handling (try/except): Catches ValueError exceptions during
object creation to display user input errors without crashing the program.

In this program we will understand the concept of polymorphism in python
Polymorphism is a concept in object-oriented programming that allows objects of different classes 
to be treated as objects of a common superclass.
This allows for greater flexibility and code reuse, as the same method or function can be used on

"""
from datetime import datetime
class Car :
    def __init__(self, brand,model):
        self.brand = brand
        self.model = model

    @property
    def model(self, ):
            return self._model
    
    @model.setter
    def model(self,value):
            if value > datetime.now().year or value < 1886:
                raise ValueError("Model year must be between 1886 and 2026")
            self._model = value

    def start(self):
        print(f"Initializing engine of {self.brand} ")
        print(f"The model is {self.model}")

class Electric_Car(Car):
    def __init__(self, brand, model, battery_kwh):
        super().__init__(brand,model)
        self.battery_kwh = battery_kwh

    def start(self):
        super().start()
        print(f"Battery at {self.battery_kwh} kwh. Silent drive ready")

    

Brand_name = str(input("Enter Brand Name : "))
Model_year = int(input("Enter Model Year : "))
Battery_capacity = int(input("Enter Battery Capacity : "))

try:
    ev = Electric_Car(Brand_name, Model_year, Battery_capacity)
    ev.start()
except ValueError as e:
    print(f"\nCould not create car -> {e}")
    print(f"User entered -> Brand: {Brand_name}, Year: {Model_year}, Battery: {Battery_capacity}")

print("\nProgram finished smoothly!")

