spam = {'color': 'red', 'age': 42}
for v in spam.values():  # values() method references the values only
    print(v)
    
for k in spam.keys():  # keys() method references the keys only
    print(k)
    
for i in spam.items():  # items() method references both values and keys; note this returns tuples, NOT lists
    print(i)
    
spam = {'color': 'red', 'age': 42}
print(spam.keys())  # Returns tuples
print(list(spam.keys()))  # Converts tuples to a true list

spam = {'name': 'Zophie', 'age': 7}
print('name' in spam.keys())  # Returns boolean depending on whether 'name' exists as a key
print('Zophie' in spam.values())
print('color' in spam.keys())
print('color' not in spam.keys())
print('color' in spam)