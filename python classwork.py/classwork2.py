# a = input(4859)
# b = input(rahul)


'''a = input("enter the first no.")
b = input("enter the second no.")
print(a + b)
print(int(a) + int(b))'''

x = 1001
print(bin(x))

x = 495
print(oct(x))

x = 101001
print(oct(x))

x = 495
print(chr(x))
y = 587
print(chr(y))
p = 'h'
print(ord(p))

a = 49
b = 38
c = 83
print(a + b + c)
print(a,b,c ,sep = " ")
print("end of\n program")
# print("this is "%t" friday")


a = 0b101101
print(a<<2)
print(a>>2)
print(bin(a<<2))
print(bin(a>>2))


a = 2
b = 0
c = 3
print(a and b or c)
print(a or b and c)


a = 10
b = 20
print(a,"is greater than","=",a>b)
print("%d is greater than %d = " %(a,b),a>b)
print("%d is greater than %d = %s" %(a,b,a>b))
print("{} is greater than {} = " .format(a,b), a>b)
print("{} is greater than {} = " .format(b,a), a>b)
print(f"{a} is greater than {b}=",a>b)


a = 53.848
print(f"{a:.2f}")