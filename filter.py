# There are three higher order functions 
#which are map , filter and reduce
# They are used to perform operations on iterables.
#Map function : this function will apply the specified function to each item in the iterable.

#filter function : this function will filter 
# the items in the iterable based on the specified condition.

#reduce function : this function will reduce the iterable to a single
#  value by applying the specified function (Like multiply or add the whole iterables and than give the output.

#now we will write a code which will filter the even numbers from the list of numbers using filter function
# we do this in three steps 
#create a function which separates even with odd 
# create a variable named even_numbers and filter the list with the function
#print the output
from functools import reduce


numbers = [1,2,3,4,5,6,7]

is_even = lambda x: x%2 == 0

even_numbers = list(filter(is_even,numbers))

print(even_numbers)
# So this how filter works

# now we want every data should have a unique id we will give here use map

data = ['zahid', 'sameer', 'razi', 'sulaiman', 'joseph']

# now we want to know id or sequence of the name so for it
def get_id(name):
    return name + " " + str(data.index(name)+1) # here function
    #will return name and index value +1 
    # #which will start from zero

id_data = list(map(get_id,data))

print(id_data)

# now we will learn reduce 
# reduce will reduce the iterable to a single value by applying 
# the specified function (Like multiply or 
# add the whole iterables and than give the output.

total = [1,2,3,4,5]

summation = lambda x,y : x+y

# Using reduce to add all the numbers in the list
sum_total = reduce(summation, total)

print(sum_total)

# so this is how we can use map, filter and reduce functions in python.