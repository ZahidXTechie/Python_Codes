# we will learn membership and identity operators in python 
a = [1,2,3]
b = [1,2,3]
c = a

#Here we start identity operations
# There are two types in identity operators 
# is which will check if two variables pointing to the same object
# is not wil check if two variables are not pointing to the same object
print(a is b) # both a and b have same values but they are not pointing to the same object
print(b is c)
print(a is c) # a and c are pointing to the same object 

print("--------------------------")
# now we will check with is not operator
print(a is not b) # a is not b because values are same but they are pointing to different objects 
print(b is not c)
print(a is not c)


print("------------------------")
# now we will check membership operators
# membership operators are used to check if a value is present in a sequence or not
# membership operators are of two types
# in which will check if a value is present in a variable or not
# not in which will check if the value described is not in the variable

fruits = ["banana" , "orange", "apple"]
print("banana" in fruits)
print("grapes" in fruits)
print("orang" in fruits)

print("----------------------------")

# now we will check not in which will print true if a value is not in the variable

print("grapes" not in fruits)
print("tiger" not in fruits)
print("apple" not in fruits)


print("----------------------------")
