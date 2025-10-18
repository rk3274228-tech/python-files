l = [4,65,345,52,16, "Rahul", True]
# print(l)
# print(type(l))
# print(l[0])
# print(l[5])
# print(l[6])

print(l[-3])
print(l[4])  #len(l)-3

if 5 in l:
    print("Yes")
else:
    print("No")

# same thing applies for strings as well!
if "hu" in "Rahul":
    print("Yes")

print(l)
print(l[:])
print(l[1:6:2])

lst = [i*i for i in range(10)]
print(lst)

lst = [i**2 for i in range(10)]
print(lst)

lst = [i*i for i in range(10) if i%2 == 0]
print(lst)