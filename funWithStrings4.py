# partition() method separates a string into a tuple: before separator, separator itself, after separator
print('Hello, world!'.partition('w'))
print('Hello, world!'.partition('world'))
print('Hello, world!'.partition('o'))  # If the partition appears multiple times, only the first occurrence is processed
print('Hello, world!'.partition('XYZ'))  # If the partition can't be found, returns entire string and two blanks
before, sep, after = 'Hello, world!'.partition(' ')  # The tuple returned by partition() can be unpacked like any other
print(before)
print(after)

# rjust() and ljust() methods will fill with spaces
print('Hello'.rjust(10))
print('Hello'.rjust(20))
print('Hello, World'.rjust(20))
print('Hello'.ljust(10))
# Can specify an optional fill character besides spaces
print('Hello'.rjust(20, '*'))
print('Hello'.ljust(20, '-'))
# center() method works like ljust() and rjust(), but centered
print('Hello'.center(20))
print('Hello'.center(20, '='))
# strip(), rstrip(), and lstrip() strip whitespace from left and/or right of strings
spam = '        Hello, World        '
print(spam.strip())  # Strips both sides
print(spam.lstrip())  # Strips only left side
print(spam.rstrip())  # Strips only right side
# Can optionally specify characters to strip from either side (order doesn't matter)
spam = 'SpamSpamBaconSpamEggsSpamSpam'
print(spam.strip('Spam'))
print(spam.strip('ampS'))
print(spam.strip('mapS'))

# ord() returns Unicode code points (numerical representations) for each character, chr() converts Unicode code point to its character
print(ord('A'))
print(ord('4'))
print(ord('!'))
print(chr(65))