# Declare a dictionary with curly braces; size, color, and disposition are the keys
myCat = {'size': 'fat', 'color': 'gray', 'disposition': 'loud'}
print(myCat['size'])  # Access a dictionary value through its key
print('My cat has ' + myCat['color'] + ' fur.')

# Dictionaries can use integers as keys, but they can be any integer, don't have to be sequential, and don't have to start at 0
spam = {12345: 'Luggage combination', 42: 'The Answer'}

# Lists are ordered, so when comparing, each value is compared one at a time in order
spam = ['cats', 'dogs', 'moose']
bacon = ['dogs', 'moose', 'cats']
print(spam == bacon)

# Dictionaries are unordered, so two dictionaries match as long as they have the same values regardless of order
eggs = {'name': 'Zophie', 'species': 'cat', 'age': '8'}
ham = {'species': 'cat', 'age': '8', 'name': 'Zophie'}
print(eggs == ham)

spam = {'name': 'Zophie', 'age': 7}
# print(spam['color'])  # Generates a KeyError because we're trying to access a key that doesn't exist