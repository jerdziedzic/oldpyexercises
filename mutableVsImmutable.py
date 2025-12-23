# Lists are mutable because values can be added, removed and changed; strings are immutable because you can't assign single characters

name = 'Zophie a cat'
# name[7] = 'the'  # Fails because strings are immutable

# Can use the following slicing and concatenation process to "mutate" a string instead
newName = name[0:7] + 'the' + name[8:12]
print(newName)

eggs = [1, 2, 3]
eggs = [4, 5, 6]  # Does not modify first declaration of eggs list, just overwrites it completely
print(eggs)

# One possible way to modify values in a list:
eggs = [1, 2, 3]
del eggs[2]
del eggs[1]
del eggs[0]
eggs.append(4)
eggs.append(5)
eggs.append(6)