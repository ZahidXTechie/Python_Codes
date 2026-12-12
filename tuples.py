"""
In this program we will create tuple and apply some operations on it
1. create a tuple
2. find the length of tuple
3.Add items in tuple
4.check for an item in tuple
5.access items in tuple
6.loop through tuple
"""

fruits = ("Apple", "banana", "orange", "grapes")
print(len(fruits))
temp = list(fruits)
temp.append("cherry")
fruits = tuple(temp)
if "orange" in fruits:
    print("yes orange is in fruits")

print(fruits[3])
for i in fruits:
    print(i)