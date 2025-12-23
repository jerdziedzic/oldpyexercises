import re

# Python's regular expressions are greedy by default and will match the longest result possible
greedyHaRegex = re.compile(r'(Ha){3,5}')
mo1 = greedyHaRegex.search('HaHaHaHaHa')
print(mo1.group())

# The ? makes the preceding expression non-greedy (lazy) which matches the shortest result possible
nongreedyHaRegex = re.compile(r'(Ha){3,5}?')
mo2 = nongreedyHaRegex.search('HaHaHaHaHa')
print(mo2.group())

# findall() method returns all matches, not just the first
phoneNumRegex = re.compile(r'\d\d\d-\d\d\d-\d\d\d\d')
mo = phoneNumRegex.search('Cell: 415-555-9999 Work: 212-555-0000')  # Regular search() method for comparison's sake
print(mo.group())
mo = phoneNumRegex.findall('Cell: 415-555-9999 Work: 212-555-0000')  # findall() returns a list of tuples
print(mo)

# Another findall() example, this one with groups
phoneNumRegex = re.compile(r'(\d\d\d)-(\d\d\d)-(\d\d\d\d)')
mo = phoneNumRegex.findall('Cell: 415-555-9999 Work: 212-555-0000')
print(mo)