for i in [0, 1, 2, 3]:  # Mixing for loops with list values
    print(i)
    
# Iterate through indexes of a list
supplies = ['pens', 'staplers', 'flamethrowers', 'binders']
for i in range(len(supplies)):
    print('Index ' + str(i) + ' in supplies is: ' + supplies[i])

# Use the 'in' operator to determine whether or not an item is in a list
finder = 'howdy' in ['hello', 'hi', 'howdy', 'heyas']
print(finder)
spam = ['hello', 'hi', 'howdy', 'heyas']
print('cat' in spam)

# The standard but less-efficient way of unpacking a list by assigning each value to a variable
cat = ['fat', 'gray', 'loud']
size = cat[0]
color = cat[1]
disposition = cat[2]

# Accomplishing the same as above with tuple unpacking (must match length of list exactly or you will get a ValueError
cat = ['fat', 'gray', 'loud']
size, color, disposition = cat
