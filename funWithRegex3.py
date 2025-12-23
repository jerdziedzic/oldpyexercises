# The * means "match zero or more"
import re

batRegex = re.compile(r'Bat(wo)*man')  # The * means to match any number of 'wo's, including zero
mo1 = batRegex.search('The Adventures of Batman')
print(mo1.group())
mo2 = batRegex.search('The Adventures of Batwoman')
print(mo2.group())
mo3 = batRegex.search('The Adventures of Batwowowowoman')
print(mo3.group())

batRegex = re.compile(r'Bat(wo)+man')  # The + means to match one or more 'wo's (will not match zero)
mo1 = batRegex.search('The Adventures of Batwoman')
print(mo1.group())
mo2 = batRegex.search('The Adventures of Batwowowowoman')
print(mo2.group())
mo3 = batRegex.search('The Adventures of Batman')  # This returns an empty set
print(mo3 == None)

# Using {} means you want to match the preceding group a specific number of times (either a single number or a range)
haRegex = re.compile(r'(Ha){3}')
mo1 = haRegex.search('HaHaHa')
print(mo1.group())
mo2 = haRegex.search('Ha')
print(mo2 == True)