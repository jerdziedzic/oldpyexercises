# Returns True if a string startswith() or endswith() the given value (this includes being equal)
print('Hello, world!'.startswith('Hello'))
print('Hello, world!'.endswith('world!'))
print('abc123'.startswith('abcdef'))
print('abc123'.endswith('12'))
print('Hello, world!'.startswith('Hello, world!'))
print('Hello, world!'.endswith('Hello, world!'))

# join() method concatenates list items into a single string with the calling value as a separator
print(', '.join(['cats', 'rats', 'bats']))
print(' '.join(['My', 'name', 'is', 'Simon']))
print('ABC'.join(['My', 'name', 'is', 'Simon']))

# split() method separates a string into a list of strings, one per word
print('My name is Simon'.split())  # Default is splitting by whitespace
print('MyABCnameABCisABCSimon'.split('ABC'))  # Can pass a different delimiter besides whitespace
print('My name is Simon'.split('m'))
spam = '''Dear Alice,
How have you been? I am fine.
There is a container in the fridge
that is labeled "Milk Experiment."

Please do not drink it.
Sincerely,
Bob'''
print(spam.split('\n'))