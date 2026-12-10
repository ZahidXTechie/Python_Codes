# in this program we have to write a code which will print the
# digits in reverse order

number = int(input("Enter your integer"))

reverse_num = 0
while number > 0:
    remainder = number % 10
    reverse_num = (reverse_num*10) + remainder
    number = number//10
print("The reverse number is : ",reverse_num)
# this code explanation is written in ur notebook dream dont work unless you do book was used for machine learning with python 