# def average(a=5, b=1):
#     print("The average is:", (a+b)/2)


def average(*numbers):
    # print(type(numbers))
    sum = 0
    for i in numbers:
        sum = sum + i
        # print("Average is: ", sum / len(numbers))
        # return 9
        return sum / len(numbers)

# average(4,6)
# average(b=7)

# average(10,6,8)
c = average(4, 8)
print(c)

