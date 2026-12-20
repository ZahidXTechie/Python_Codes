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
        
        if value > 2026:
            print("Year can't be greater than present year")
        else:
            self._model = value
            print(f"Model year set to {value}")

    def info(self):
        print(f"The car is {self.brand} and model is {self.model}")

c = Car("BMW",2026)
print(c.model)
new_model = int(input("Enter the new model year: "))
c.model = new_model
