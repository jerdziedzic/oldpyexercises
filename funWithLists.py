spam = ['cat', 'bat', 'rat', 'elephant']  # Declare values for the spam list

# Show values assigned to various list indexes
print(spam[0])
print(spam[1])
print(spam[2])
print(spam[3])

print(['cat', 'bat', 'rat', 'elephant'][3])  # Use an index directly with a list

print('Hello, ' + spam[0])  # Concatenate a string with a list value
print('The ' + spam[1] + ' ate the ' + spam[0] + '.')  # Another example of concatenation

# print(spam[10000])  # Generates an IndexError
# print(spam[1.0])  # Generates a TypeError

spam_plus = [['cat', 'bat'], [10, 20, 30, 40, 50]]  # Declare a list that contains other lists

# Show values assigned to various list indexes
print(spam_plus[0])
print(spam_plus[0][1])
print(spam_plus[1][4])

print(spam[-1])  # Displays the contents assigned to the last index on a list
print(spam[-3])  # Displays the contents assigned to the third-to-last index on a list
print('The ' + spam[-1] + ' is afraid of the ' + spam[-3] + '.')  # Concatenation with negative list values

# Use slice notation to take sample lists from a larger list
print(spam[0:4])
print(spam[1:3])
print(spam[0:-1])
print(spam[:2])  # Omitting the first index defaults to 0
print(spam[1:])  # Omitting the second index defaults to the length of the list (all the way to the end value)
print(spam[:])   # Omitting both indexes provides the entire list

print (len(spam))  # len function returns the length of a list

# Index values can be used to change individual values on a list
spam[1] = 'aardvark'
print(spam)
spam[2] = spam[1]
print(spam)
spam[-1] = 12345
print(spam)

# Additional examples of list operations
print([1, 2, 3] + ['A', 'B', 'C'])
print(['X', 'Y', 'Z'] * 3)  # Use * to create copies of list values
spam_rev = [1, 2, 3]
spam_rev = spam_rev + ['A', 'B', 'C']

# Delete a single value from a list, which causes all values afterwards to shift up one value (-1 index)
del spam[2]
print(spam)
del spam[2]
print(spam)