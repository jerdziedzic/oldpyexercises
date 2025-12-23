eggs = ('hello', 42, 0.5)  # An example of the tuple data type
print(eggs[0])
print(eggs[1:3])
print(len(eggs))
# eggs[1] = 99  # Fails with a TypeError because tuples are immutable

print(type(('hello',)))  # Comma after a single value specifies that this is a tuple
print(type(('hello')))  # Single value is treated as a string

print(tuple(['cat', 'dog', 5]))  # Converts list to a tuple
print(list(('cat', 'dog', 5)))  # Converts tuple to a list
print(list('hello'))  # Converts string to a list of its individual characters