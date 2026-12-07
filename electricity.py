# In this program we will calculate the electiricity bill 

customer_id = int(input("Enter cusotmer id: "))
customer_name = str(input("Enter customer name: "))
units_consumed = float(input("Enter units used: "))

if units_consumed < 200 :
    charge = 1.3
elif units_consumed > 200 and units_consumed < 400:
    charge = 1.5
else:
    charge = 2.00

bill_amount = units_consumed * charge
sur_charge = bill_amount*15 /100
total_amount = bill_amount + sur_charge
print("///////////////////////////////")
print("///////////////////////////////")
print("Electricity Bill")
print("///////////////////////////////")
print("Your Id is : ", customer_id)
print("Your Name is : ", customer_name)
print("Units consumed : ", units_consumed)
print("Bill amount : ", bill_amount)
print("Surcharge : ", sur_charge)
print("Total amount : ", total_amount)