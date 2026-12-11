"""
In this program we will understand how to find factorial of a number
non recursively
"""
def factorial(n):
   
        factorial = 1
        if n<0:
            print("Factorial does not exist for negative numbers")
        elif n == 0:
            print("Factorial of zero is ", factorial)
        else:
            for i in range(1,n+1):
                if n>0:
                    factorial = factorial * i

            print("The factorial of given number is ", factorial)

num = int(input("Enter a number for factorial: "))
factorial(num)