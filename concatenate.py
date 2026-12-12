string1 = 'I am '
string2 = 'Iron Man'

string3 = string1+string2 #concatenation of two strings
print(string3)

string4 =  string1[2:] + string2[:4] + " "  #concatenation of two strings using slicing
print(string4)

string6 = string2[::-1]
print(string6)

string5="abc"
res=[]
for i in range(len(string5)):
       for j in range(i+1,len(string5)+1):
            res.append(string5[i:j]) 
print(res)
"""
The res var have two loops in it 
first loop will take the first index of the string and second loop will take the last index of the string
"""
# this will give all the possible substrings of a string