# Shorthand regex classes
# \d = any numeric digit
# \D = any character that is NOT a numeric digit
# \w = any letter, digit, or the underscore character
# \W = any character that is NOT a letter, digit, or the underscore character
# \s = any space, tab, or newline character
# \s = any character that is NOT space, tab, or newline
import re

xmasRegex = re.compile(r'\d+\s\w+') # Returns text with any number of digits, followed by a space, follwed by any number of letters/digits/underscores
mo = xmasRegex.findall('12 drummers, 11 pipers, 10 lords, 9 ladies, 8 maids, 7 swans, 6 geese, 5 rings, 4 birds, 3 hens, 2 doves, 1 partridge')
print(mo)

# Can define your own character classes with brackets
vowelRegex = re.compile(r'[aeiouAEIOU]')  # Pattern for matching all vowels
mo = vowelRegex.findall('RoboCop eats baby food. BABY FOOD.')
print(mo)

# Can use a caret right after a class' opening bracket to make it a NOT
consonantRegex = re.compile(r'[^aeiouAEIOU]')  # Pattern for matching all vowels
mo = consonantRegex.findall('RoboCop eats baby food. BABY FOOD.')
print(mo)

# Can also use a caret at the start of a regex to indicate that a match must occur at the BEGINNING of searched text
beginsWithHello = re.compile(r'^Hello')
mo = beginsWithHello.search('Hello, world!')  # This matches since it starts with Hello
print(mo)
print(beginsWithHello.search('He said hello.') == None)  # This doesn't match since hello occurs later

# Can also use a dollar sign at the end of the regex to indicate the string must END with a pattern
endsWithNumber = re.compile(r'\d$')
mo = endsWithNumber.search('Your number is 42')
print(mo)
print(endsWithNumber.search('Your number is forty-two.') == None)  # Returns an empty value since there are no digits to match

# Can combine ^ and $ to indicate that the entire string must match a regex
wholeStringIsNum = re.compile(r'^\d+$')
mo = wholeStringIsNum.search('1234567890')  # Matches since it only consists of digits
print(mo)
print(wholeStringIsNum.search('12345xyz67890') == None)  # Does not match since there are alphabeticals
print(wholeStringIsNum.search('12   34567890') == None)  # Does not match since there are spaces

# Dot matches any character except a newline
atRegex = re.compile(r'.at')
mo = atRegex.findall('The cat in the hat sat on the flat mat.')
print (mo)

# Dot star matches anything, always in Greedy Mode. Dot question mark matches all in a non-greedy fashion
nameRegex = re.compile(r'First Name: (.*) Last Name: (.*)')
mo = nameRegex.search('First Name: Al Last Name: Sweigart')
print(mo.group(1))
print(mo.group(2))
nongreedyRegex = re.compile(r'<.*?>')  # Greedy match
mo = nongreedyRegex.search('<To serve man> for dinner.>')
print(mo.group())
greedyRegex = re.compile(r'<.*>')  # Non-greedy match
mo = greedyRegex.search('<To serve man> for dinner.>')
print(mo.group())
# Can pass DOTALL as the second argument to re.compile(), you can make the dot match ALL characters including newline
noNewLineRegex = re.compile('.*')
mo = noNewLineRegex.search('Serve the public trust.\nProtect the innocent.\nUphold the law.').group()
print(mo)
newLineRegex = re.compile('.*', re.DOTALL)
mo = newLineRegex.search('Serve the public trust.\nProtect the innocent.\nUphold the law.').group()
print(mo)