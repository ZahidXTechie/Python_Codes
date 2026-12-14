brothers = {
    "Zaki":"Restaurant Manager",
    "Razi": "Neemans Store Manager",
    "Sameer": "Wholesale store manager",
    "Zahidh":"Engineering Student"
}

print(brothers)
print(len(brothers)) #it will print the length of dictionary
brothers["Zahidh"]="AI Engineer at Amazon" #this is the update function
print(brothers)
print(brothers.items()) #it will print in pairs 

# now we will print the dictionary in formatted manner
for key,value in brothers.items():
    print(f"I am {key} and i work as {value}")
