p = int(input("Enter the principal amount: " ))
r = int(input("Enter rate of interest: "))
t= int(input("Enter number of months: "))
calc = p*r*t/100
total_amount = p + calc
print("Your principal amount is : ", p)
print("Your rate of interest is : ", r)
print("for number of months is : ", t)
print("Your total interest will be : ",calc)
print("Your total amount will be : ",total_amount)
