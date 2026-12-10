# In this program we will write code of how to find a factorial 
num = int(input("Enter a number to find its factorial: "))
factorial = 1 
for i in range(1, num+1):
    factorial = factorial*i

print("The factorial of", num ,"is ", factorial)