"""
Now we will understand how oops works in python
we will create a class and then create an object of that class

"""
class Person:
    name = 'zahid'
    occ ='Developer'

    def info(self):
        print(f"{self.name} is a {self.occ}")


a = Person()
a.name = 'furqan'
a.occ = 'quality engineer' 
a.info()

b = Person()
b.name = 'salman'
b.occ = 'github operator'
b.info()

"""
Constructor:
now as u can see the upper code its really a mess to first get person than 
get a values into person. entities than call info 
so we have another method which reduce this effort and it is 
called as 'Decorator'

constructor contains of an initializing function called __init__
when we use it we initialize the values of a and b in class itself
that it knows that using Person class these values are generated
so this how we work:
def __init__(self,name,occ):
    self.name = name this will define the current value of name which could be a.name wil be given 
    to class name value
    self.occ = occ here also same 
def info(self):
    print(f"{self.name} is a {self.occ})

now here's where we will pass arguments for init function
a = Person("Zahid", "Developer")
b = Person("salman", "watchman")
than call the function inside of class to confirm we got values inside of name and occ
a.info()
b.info()
"""

#now lets build using a constructor

class Student:
    def __init__(self, name , grade):
        self.name = name
        self.grade = grade
    def info(self):
        print(f"{self.name} got {self.grade} grade")

a = Student("Zahidh", "A")
b = Student("Javeed","B")
c = Student("Abbas","C")

a.info()
b.info()
c.info()