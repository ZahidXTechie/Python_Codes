# in this program we will print a triangle of numbers 
#which will help us understand patterns

num = int(input("Enter number of rows: "))
for i in range(1, num+1):
    
    for j in range(1,i+1):
        print("*", end=" ") # it will print j and stays on the same line because end says end on same line

    print()# as j loop exits it will go on the next line of the output


# now to print a perfect triangle we will use the below code
num = int(input("Enter number of rows for the triangle: "))
for i in range(1, num+1):
        
        print(" " * (num - i), end=" ")# it will print space and stays on the same line because end says end on same line

        for j in range(1,i+1):
            print("*", end=" ") # it will print j and stays on the same line because end says end on same line

        print()# as j loop exits it will go on the next line of the output