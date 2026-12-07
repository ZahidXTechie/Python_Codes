# #swap program will swap the values of two variables
# # there will be two methods of doing it 
# # 1. without using temporary variable 

# a = int(input("Enter value of a : "))
# b = int(input("Enter value of b : "))
# print("a= ", a )
# print("b=", b)

# a,b = b,a # it will replace the values of a in b and b in a
# print("---------------------------")
# print("AFTER SWAPPING VALUES")
# print("a = ", a)
# print("b = ", b)

# NOW method 2 
# using temp variables

c = int(input("Enter value of c : "))
d = int(input("Enter value of d : "))
print("----------------------")
print("c = ", c)
print("d = ", d)
print("-----------------------")
temp = c
c = d
d = temp
print("after swapping ")
print("c = ", c)
print("d = ", d)