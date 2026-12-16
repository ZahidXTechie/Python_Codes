"""
Decorators are used to modify the behavior of a function or class. In Python,
 decorators are often used to add functionality to existing code in a clean and readable way.
"""

def decorator(func):
    def wrapper(*args, **kwargs): # args and kwargs are used to pass parameters to a function inside of function
        #*args are passed as tuples and **kwargs are passed as list
        print("Good Morning")
        result = func(*args, **kwargs)
        print(result)
        print("Thanks for using this function")
        return result
        
    return wrapper


@decorator
def add(a,b):
    return a+b

add(5,6)