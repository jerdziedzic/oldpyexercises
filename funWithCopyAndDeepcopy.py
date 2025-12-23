import copy  # Imports the module for copy and deepcopy (deepcopy is used with a list containing other lists)
spam = ['A', 'B', 'C', 'D']
print(id(spam))
cheese = copy.copy(spam)  # Creates a copy of spam with a different id number
print(id(cheese))
cheese[1] = 42
print(spam)
print(cheese)