import random

# enumerate() as an alternative to range(len(somelist))
supplies = ['pens', 'staplers', 'flamethrowers', 'binders']
for index, item in enumerate(supplies):
    print('Index ' + str(index) + ' in supplies is: ' + item)

# random.choice() function selects a random value from a list
pets = ['Dog', 'Cat', 'Moose']
print(random.choice(pets))
print(random.choice(pets))
print(random.choice(pets))

# random.shuffle() function randomly reorders the items in a list
people = ['Alice', 'Bob', 'Carol', 'David']
random.shuffle(people)
print(people)
random.shuffle(people)
print(people)
random.shuffle(people)
print(people)

# Using the index method to perform reverse lookup of a value (provide value and get index in return)
spam = ['hello', 'hi', 'howdy', 'heyas']
print(spam.index('hello'))
print(spam.index('heyas'))
# print(spam.index('howdy howdy howdy'))  # Would generate a ValueError

spam = ['Zophie', 'Pooka', 'Fat-tail', 'Pooka']
print(spam.index('Pooka'))  # Since there are duplicate Pooka entries, only the first one is returned

# Using the append() method to append a value to the end of a list
spam = ['cat', 'dog', 'bat']
spam.append('moose')
print(spam)

# Using the insert() method to insert a value at index 1, all other values move forward one index number
spam = ['cat', 'dog', 'bat']
spam.insert(1, 'chicken')
print(spam)

# Using the remove() method to remove a value from a list; removes both value and its index, and all values move back one index number
spam = ['cat', 'bat', 'rat', 'elephant']
spam.remove('bat')  # Alternatively, the del statement can be used to remove by index value
print(spam)

# Using the sort() method to arrange list values numerically
spam = [2, 5, 3.14, 1, -7]
spam.sort()
print(spam)

# Using the sort() method to arrange list strings alphabetically
spam = ['ants', 'cats', 'dogs', 'badgers', 'elephants']
spam.sort()
print(spam)
spam.sort(reverse=True)  # Passing a value of True for the reverse keyword argument causes the values to be sorted in reverse
print(spam)

spam = ['a', 'z', 'A', 'Z']
spam.sort()  # Sorts by ASCII numerical value (so capital letters always come before lowercase)
print(spam)
spam.sort(key=str.lower)  # Sorts in regular alphabetical order (treats all items as lowercase regardless of capitalization)
print(spam)

spam = ['cat', 'dog', 'moose']
spam.reverse()  # Call the reverse() method to reverse item order in a list
print(spam)