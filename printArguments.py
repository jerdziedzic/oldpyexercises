# Prints on separate lines because print() adds a newline by default
print('Hello')
print('World')

# Prints on one line because the optional end keyword argument takes the place of the default newline
print('Hello', end = '')
print('World')

# Prints with a space between since that is the default print() behavior
print('cats', 'dogs', 'mice')

# Prints with a comma between because the optional sep keyword argument takes the place of the default space
print('cats', 'dogs', 'mice', sep = ',')