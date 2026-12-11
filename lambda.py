# A lambda function is a small anonymous function. 
# A lambda function can take any number of arguments, 
# but can only have one expression.

sum = lambda x:x+2

print(sum(2))

# we can pass a function in an argument of another function

def multiply(fx,value):
    return fx(value)+10
    


print(multiply(sum,2))