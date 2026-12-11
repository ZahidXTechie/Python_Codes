# # in this program we will write code to print all numbers 
# # from a range of numbers which are prime numbers     

start_range = int(input("Enter the start range: "))
end_range = int(input("Enter the range end: "))

for num in range(start_range , end_range+1):
    if num > 1:
        for i in range(2,num):
            if (num%i ==0):
                break
        else:
                print(num)
