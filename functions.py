"""
In this program we will learn how to write functions and 
how to pass parameters to functions and how to give arguments to the function
what is scope of a variable inside a function 
"""
# so function is block of code which is used to perform a specific task 
# or we want to repeat it multiple times 

#we define a function using def keyword and after def we put name to the function

a = 20
print("Value of a outside function ",a)
name = input("Enter your name: ")
def my_function(name,lname):
    print("Hello from a function")
    # we will learn how to pass parameters to a function
    print("Hello My name is ", name)
    print("My name is ",name+" "+lname)
    # now we will understand scope of a variable inside and outside of function
    a =10
    print("Value of a inside function ",a)
    # NOW lets write a function which will give your surname
    # what ever u put the name there

my_function(name, "Khan") # calling the function to execute it
# The name zahid is an argument which is passed to the function
#  my_function and it will be received by the parameter name

