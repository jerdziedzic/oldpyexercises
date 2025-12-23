# \d = digit from 0-9
# \d{3}-\d{3}-\d{4} = matches 3 digits, dash, 3 digits, dash, four digits (phone number)
# Can test a regex with something like https://pythex.org
import re  # Imports regex module
phoneNumRegex = re.compile(r'\d\d\d-\d\d\d-\d\d\d\d')  # Create a regex to match phone number format
mo = phoneNumRegex.search('My number is 415-555-4242.')  # search() method returns None or a Match object
print('Phone number found: ' + mo.group())

phoneNumRegex = re.compile(r'(\d\d\d)-(\d\d\d-\d\d\d\d)')  # Adding parenthesis will create groups in a regex
mo = phoneNumRegex.search('My number is 415-555-4242.')
print(mo.group(1))  # Matches group 1
print(mo.group(2))  # Matches group two
print(mo.group(0))  # Matches all matched text
print(mo.group())  # Matches all matched text

print(mo.groups())  # Returns a tuple of all the group values
areaCode, mainNumber = mo.groups()  # Unpack the group values into separate variables
print(areaCode)
print(mainNumber)

# Regexes need the following escaped: \. \^ \$ \*  \? \{ \} \[ \] \\ \| \( \)  (not doing this leads to unterminated subpattern errors)
phoneNumRegex = re.compile(r'(\(\d\d\d\)) (\d\d\d-\d\d\d\d)')  # Using \( and \) to escape parenthesis
mo = phoneNumRegex.search('My phone number is (415) 555-4242.')
print(mo.group(1))
print(mo.group(2))

