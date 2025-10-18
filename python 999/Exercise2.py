import time
# timestamp = time.strftime('%H:%M:%S')
# print(timestamp)
# print(type(timestamp))

# t = time.localtime()
# current_time = time.strftime("%H:%M:%S", t)
# print("Current Time =", current_time)

# t = time.strftime('%I:%M:%S %p')
# print("Current Time =", t)

t = time.strftime('%H:%M:%S')
hour = int(time.strftime('%H'))
hour = int(input("Enter hour: "))
print(hour)

if hour>=0 and hour<12:
    print("Good Morning")
elif hour>=12 and hour<17:
    print("Good Afternoon")
else:
    print("Good Evening")