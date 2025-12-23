spam = "That is Alice's cat."  # The single quote does not cause an error here because the string is enclosed in double quotes

print('\'\"\t\n\\')  # Escape characters for ' " tab newline and \
print("Hello there!\nHow are you?\nI'm doing fine.")
print(r'That is Carol\'s cat.')  # The r makes this a raw string, which ignores escape characters and prints all backslashes; good for path names

# Triple double quotes denote a multiline comment
"""This is a test Python program.
Written by Al Sweigart al@inventwithpython.com

This program was designed for Python 3, not Python 2.
"""

# Strings can be sliced and referred to with indexes just like lists are
spam = 'Hello, world!'
print(spam[0])
print(spam[4])
print(spam[-1])
print(spam[0:5])
print(spam[:5])
print(spam[7:])

fizz = spam[0:5]
print(fizz)

# in and not operators can be used with strings
print('Hello' in 'Hello, World')
print('Hello' in 'Hello')
print('HELLO' in 'Hello, World')  # These are case-sensitive, so this will evaluate to False
print('' in 'spam')
print('cats' not in 'cats and dogs')