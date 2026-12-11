# now we will create a simple calculator

"""
This calculator will have 5 steps in it 
1. variable of num1 and num2 will be taken as input
2. functions will be created like addition subtract multiply and divide
3. 1,2,3,4 numbers will be printed after taking input which will indicate 
this 1.addition 2. subtraction 3. multiplication 4. Division
4. Whatever key user puts we will do that operation ex: user input 2 
if statements will run if choice ==1 add (false), if choice ==2 subtract (true) and
5. after check on the line of code we will pass argument in subtract as num1 and num2
"""

add = lambda x,y:x+y
subtract = lambda x,y:x-y
multiply = lambda x,y : x*y
division = lambda x,y :x//y



print("For addition press 1")
print("For subtraction press 2")
print("For multiplication press 3")
print("For Division press 4")
choice = int(input("Enter your choice : "))
choices = [1,2,3,4]
if choice in choices:
    num1 = float(input("Enter number one : "))
    num2 = float(input("Enter number two : "))

if choice == 1:
    print(add(num1 ,num2))
elif choice ==2:
    print(subtract(num1,num2))
elif choice ==3:
    print(multiply(num1,num2))
elif choice ==4:
    print(division(num1,num2))

else:
    print("Invalid number please choose between 1 to 4")
