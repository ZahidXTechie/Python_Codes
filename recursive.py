"""
In this program we will write a recursive function to find the factorial
of a number 
recursive function is a function which calls itself until it
 reaches the base case
"""

def factorial(n):
    
    if n<0:
        print("Factorial does not exist for negative numbers")
    elif n == 1:
        return 1
    else:
        
        return(n * factorial(n-1))

num = int(input("Enter a number for factorial: "))
result = factorial(num) 
print("The factorial of given number is ", result)