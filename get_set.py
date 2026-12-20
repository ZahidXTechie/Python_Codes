"""
Now we will understand what are getters and setters in python 
"""

# first we need to create an object 

"""
class car:
    def __init__(self,brand , model):
        self.brand = brand
        self.model = model

    def info(self):
        print(f"The car is {self.brand} and model is {self.model} ")



c = car("BMW", 2029)
c.info()
"""
#as you can see we have created a class car but we passed arguments in it i have given model as 2029
# but it cant be true bcoz model of car cant be greater than 2026 as it is year 2026
# so without changing the external code we can apply restrictions on the values of model using getters and setters

class Car :
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    @property
    def model(self):
        return self._model

    @model.setter
    def model(self, value):
        
        if value > 2026 or value < 1886:
            raise ValueError("Year should be between 1886 to 2026")
        
        
        self._model = value
           
    def info(self):
        print(f"The car is {self.brand} and model is {self.model}")


try:
    new_model = int(input("Enter the new model year: "))


    c = Car("BMW", new_model)
    c.info()
except ValueError as e:
    print(f"\nCould not create car -> {e}")
    
"""
so here  we have created a class car and we have created a constructor in it which takes brand 
and model as arguments
we have created a getter method for model which returns the value of model and we have created a
setter method for model which checks if the value of model is greater than 2026 or not
if it is greater than 2026 it will print a message that year can't be greater than present year otherwise
it will set the value of model to the given value and print a message that model year set to the given value
"""