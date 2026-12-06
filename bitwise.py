a = 10 # 1010 in binary
b = 4 # 0100 in binary
c = 5 # 0101 in binary
d = 14 # 1110 in binary
print(a & b)
print(a | b) # in or if either of the bit is 1 then it will return 1 otherwise it will return 0 
print(a ^ b)
print(~a) #in this case it will return -11 because it will return the negative of the number and then add 1 to it
print(~b) 
print(a >> 1)
print(b >> 1)
print(a << 1)
print(c << 1)
print(d << 1) # bit is 1110 and 1 bit 0 will be added to the right side so it will become 11100 which is 28 in decimal
print(d >> 2) # bit is 1110 and 2 bits 10 will be removed from the right side and 2 bits 00 will be added to the left side so it will become 0011 which is 3 in decimal
