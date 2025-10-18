# countries = ("Spain" , "Italy" ,"Germany" , "India" , "China" , "England")
# temp = list(countries)
# temp.append("Russia")    #add item
# temp.pop(4)              #remove item
# temp[2] = "Finland"      #change item
# countries = tuple(temp)
# print(countries)

# countries = ("pakistan", "Afghanistan", "Bangladesh", "Sri Lanka")
# countries2 = ("vietnam", "Inadia", "chaina")
# SouthEastAsia = countries + countries2
# print(SouthEastAsia)

tuple1 = (0, 1, 2, 3, 2, 3, 1, 3, 2)
print(tuple1.count(3))
res = tuple1.count(3)
print('Count of 3 in tuple1 id: ', res)
x = tuple1.index(3)
# x = tuple1.index(311) # ValueError: tuple.index(x): x not in tuple
print('Index of 3 in tuple1 is: ', x)
x = tuple1.index(3, 4, 8)  # search in a range (4, 8)
print('Index of 3 in tuple1 is: ', x)

l = len(tuple1)
print('Length of tuple1 is: ', l)