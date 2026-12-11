# # in this program we will create a string  and 
# # The total number of characters in the string
# 2. Repeat the string 10 times
# 3 first character of the String 
# 4. first three characters of the string

string = str(input("Enter a string: "))
count = 0

for i in range(0,len(string)):
    if i != " ":
        count =count+1
print(count)
print (string * 10)
print(string[0])
print(string[:3])