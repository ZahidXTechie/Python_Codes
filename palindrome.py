
#method 1
string = str(input("Enter a string : "))
reversed_string = string[::-1] #save the string in reverse order

if string == reversed_string:
    print("It is a palindrome")
else :
    print("it is not palindrome")


#method 2 
string = str(input("Enter a string : "))
reversed_string = ""
for i in range(len(string)-1,-1,-1):
    reversed_string = reversed_string + string[i]

if string == reversed_string:
    print("it is a palindrome")
else:
    print("it is not a palindrome")