"""
In this program we will learn about data strucutres and there types
so for this particular program we will :
create a list and apply
1. Insert() # means inserting an element in a list
2. remove() # removing an element
3. append() adding an element at last of list
4. len() it will give length of list 
5. pop() taking out an element from the list
6. clear() it will clear the list and data inside out
"""
"""
Now we will understand how will it be done
1. create a list :
var = [1,2,3,4,5,6,7,8]
2. insert an element :
var=insert[3,2]
"""

number = [1,2,3,4,5,6,7,8]
number.insert(3,9)
print(number)

# now we will remove an item from the list

number.remove(9)
print(number)

# now we will append an item in the list
number.append(10)
print(number)

# now we will find the length of list
print(len(number))

# now we will pop an element out of the list
number.pop(5) #it will remove index 5 value from the list
print(number)

#clear it will clear the list
number.clear()
print(number,"list is cleared")

