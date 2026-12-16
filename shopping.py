"""
In this program we will create shopping cart in which user can add products 
remove product , calculate total price of products and calculate updated price
of products after removing or adding more products

so lets break down how are we going to do it
firstly we will define a class naming ShoppingCart 
in this class we will write the function of adding a product
removing a product and calculating the amount of it

So to get these functionalities we need just two entities 1. Item 2. price
inside of class there will be 3 functions working 1. add item 2. remove item 3 calculate price
lets build class now
"""
class Shopping_Cart:
    def __init__(self):
        self.items = [] # an empty list which will later save all items in it

    def add_items(self, item_name , price):
        item = (item_name, price) #this will create an item which contains item_name and price
        self.items.append(item) # this will add item into items 

    def remove_items(self, item_name):
        for item in self.items:
            if item[0].lower() == item_name.lower(): #item[0] holds all the item_name values while item[1] holds price
                self.items.remove(item)
                return True
        return False

    def calcuate_price(self):
        total = 0
        for item in self.items:
            total += item[1] # item[1] holds price value so total will be price +total on every iteration
        return total
"""
So these functions are ready and now we can call the function which will pass arguments
"""
cart = Shopping_Cart()
cart.add_items("Apple", 100)
cart.add_items("Grapes", 150)
cart.add_items("Dates", 200)
cart.add_items("Honey", 300)

# Now we have called the function and passed the arguments too 

#Now lets display the number of items in cart
print("Current Items in Cart")
num = 1
for item in cart.items:
    print(num, item[0],"-",item[1])
    num+=1

print("Total Price of items in cart: ", cart.calcuate_price())

#lets try taking input from user and removing that item than again printing the updated calculation

not_required = str(input("Enter the item you want to remove: ").strip())
print("//////////////////////////////")
print("///////////////////////////////")
print("///////////////////////////////")

#for removing items from list
found = False
for item in cart.items:
    if not_required.lower() == item[0].lower():
        cart.remove_items(not_required)
        found = True
        print(f"Updated items in Cart after removing {not_required}")
        break
if found == False:
        print("Item not found in cart")

"""
After Some debugging we have successfully removed the item from cart 
after taking input from the user 
we have converted in lower case and our list also in lower case so that we can compare
it and remove the item from list if found and if not found we will print item not found in cart
"""

for item in cart.items:
    print(item[0],"-",item[1])

total_qty = cart.calcuate_price()
print("Total Quantity:", total_qty)