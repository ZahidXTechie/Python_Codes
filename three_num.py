# this code will show output of the largest number from 
# three inputs given by user

num1 = int(input("Enter number 1: "))
print("---------------------")
num2 = int(input("Enter number 2: "))
print("---------------------")
num3 = int(input("Enter number 3: "))
print("---------------------")

if num1>num2 and num1>num3 :
    print("Number 1 is the largest")
elif num2>num1 and num2>num3:
    print("Number 2 is the largest")
elif num3>num1 and num3>num2:
    print("Number 3 is the largest")
else:
    print("Either numbers are equal or invalid")