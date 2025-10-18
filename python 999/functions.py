def calculate_gmean(x, y):
    mean = (x*y)/(x+y)
    print(mean)

def isGreater(x,y):
    if(x>y):
        print("First number is greater")
    else:
        print("Second number is greater or equal")

def isLesser(x,y):
    pass


a = 9
b = 5
isGreater(a,b)
# if(a>b):
    # print("First number is greater")
# else:
    # print("Second number is greater or equal")

calculate_gmean(a,b)
# gmean1 = (a*b)/(a+b)
# print(gmean1)
c = 8
d = 9
isGreater(c,d)
# if(c>d):
    # print("First number is greater")
# else:
    # print("Second number is greater or equal")

calculate_gmean(c,d)
# gmean2 = (c*d)/(c+d)
# print(gmean2)