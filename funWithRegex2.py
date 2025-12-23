import re

# Using the | matches one of multiple expressions
heroRegex = re.compile(r'Batman|Tina Fey')
mo1 = heroRegex.search('Batman and Tina Fey')  # Searches until one of the above is encountered, then returns it
print(mo1.group())
mo2 = heroRegex.search('Tina Fey and Batman')  # Note that the first term encountered is the one returned
print(mo2.group())

batRegex = re.compile(r'Bat(man|mobile|copter|bat)')  # Use parenthesis when there are multiple choices with the same prefix
mo = batRegex.search('Batmobile lost a wheel')
print(mo.group())  # Returns the full matched text, prefix and suffix
print(mo.group(1))  # Returns just the suffix

batRegex = re.compile(r'Bat(wo)?man')  # ? indicates that the PRECEDING group is optional
mo1 = batRegex.search('The adventures of Batman')
print(mo1.group())
mo2 = batRegex.search('The adventures of Batwoman')
print(mo2.group())

# Additional example that matches phone numbers with or without area codes
phoneRegex = re.compile(r'(\d\d\d-)?\d\d\d-\d\d\d\d')
mo1 = phoneRegex.search('My number is 415-555-4242')
print(mo1.group())
mo2 = phoneRegex.search('My number is 555-4242')
print(mo2.group())