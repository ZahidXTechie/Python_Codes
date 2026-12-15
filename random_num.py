import random 
num = random.randrange(1, 100)
print(num)
num = random.randrange(1,10,2)
print(num)

random1 = [1,234,45,765,876,879,345,568,234,567,890]
print(random.choice(random1))
a_list = ['apple', 'banana', 'cherry', 'date', 'fig', 'grape', 'kiwi']
print(random.choice(a_list))

word = "Random Module"
print(random.choice(word))

# now i will shuffle a list means numbers output will be 
#jumbled
print("Before shuffle : ",random1)
random.shuffle(random1) # it will shuffle the list and give a random output
print("After shuffle : ",random1)

random.shuffle(a_list)
print("After shuffle : ",a_list)

