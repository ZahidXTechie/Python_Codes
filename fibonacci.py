# fibonacci series works in a way that 
# it calculates the next number by adding the previous two numbers 

number = int(input("enter the number you want upto fibonacci series"))

a = 0 #initializing the printing value
b = 1 # this value will always provide the next fibonacci value to a

for i in range(0,number):
    print(a , end=" ")
    c = a+b # it will give the next fibonacci value from here we will pass it to b and a
    a = b # b will hold current fibonacci value which we are passing to a
    b = c # here is where b will get the fibonacci value which is addition of previous two values
    