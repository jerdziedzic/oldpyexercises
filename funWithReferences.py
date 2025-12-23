# Demonstration that integers are immutable (cheese is a copy of spam, so overwriting spam doesn't also overwrite cheese)
spam = 42
cheese = spam
spam = 100
print(spam)
print(cheese)

# Demonstration that list values are mutable
spam = [0, 1, 2, 3, 4, 5]
cheese = spam  # The reference is being copied, not the list itself
cheese[1] = 'Hello!'  # This changes the list value
print(spam)
print(cheese)  # The cheese variable refers to the same list

# The id() function returns the memory address of where a value is stored
print(id('Howdy'))

eggs = ['cat', 'dog']  # This creates a new list
print(id(eggs))
eggs.append('moose')  # append() modifies the same list in place
print(id(eggs))
eggs = ['bat', 'rat', 'cow'] # This creates a new list with a new identity
print(id(eggs)) # eggs now refers to a completely different list