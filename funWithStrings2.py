name = 'Al'
age = 4000

print('Hello, my name is ' + name + '. I am ' + str(age) + ' years old.')  # Using string concatenation (repetitive)
print('My name is %s. I am %s years old.' % (name, age))  # Using string interpolation (note that str() doesn't have to be called to convert
print(f'My name is {name}. Next year I will be {age + 1}.')  # Using f-strings (introduced in Python 3.6)
print('My name is {name}. Next year I will be {age + 1}.')  # This is what happens if you forget the f prefix for f-string printing

spam = 'Hello, world!'
spam = spam.upper()  # Using the upper() method to return a string in all caps
print(spam)
spam = spam.lower()  # Using the upper() method to return a string in all lowercase
print(spam)

print('How are you?')
feeling = input()
if feeling.lower() == 'great':
    print('I feel great too.')
else:
    print('I hope the rest of your day is good.')
    
spam = 'Hello, world!'
print(spam.islower())  # Returns a false because there are non-lowercase characters present
print(spam.isupper())  # Returns a false because there are non-uppercase characters present
print('HELLO'.isupper())  # Returns a true because there is at least one character and all are uppercase
print('abc12345'.islower())  # Returns a true because there is at least one character and all are lowercase (numbers are ignored)
print('12345'.islower())  # Returns a false because no characters are present
print('12345'.isupper())  # Returns a false because no characters are present

print('hello'.isalpha())  # Returns True since the string is only letters and isn't blank
print('hello123'.isalpha())  # Returns False since there are numbers present
print('hello123'.isalnum())  # Returns True since the string is only letters and numbers and isn't blank
print('hello'.isalnum())
print('123'.isdecimal())  # Returns True since the string has only numeric characters and isn't blank
print('    '.isspace())  # Returns True since the string consists only of spaces, tabs, and newlines and isn't blank
print('This Is Title Case'.istitle())  # Returns True since the string consists only of words that begin with an uppercase letter followed by only lowercase letters
print('This Is Title Case 123'.istitle())  # Numerical characters are ignored
print('This Is not Title Case'.istitle())  # Lowercase n in not makes this False
print('This Is NOT Title Case Either'.istitle())  # All caps NOT makes this False