import re

# Can pass re.IGNORECASE or re.I (shortcut) to make matching case-insensitive
robocop = re.compile(r'robocop', re.I)
mo = robocop.search('RoboCop is part man, part machine, all cop.').group()
print(mo)
mo = robocop.search('ROBOCOP protects the innocent.').group()
print(mo)
mo = robocop.search('Al, why does your programming book talk about robocop so much?').group()
print(mo)

# Can use the sub() method to perform substitution on matched strings
namesRegex = re.compile(r'Agent \w+')  # Matches any word that has "Agent" before it
mo = namesRegex.sub('CENSORED', 'Agent Alice gave the secret documents to Agent Bob.') # Returns string with the substitutions applied
print(mo)

# Verbose mode tells the re.compile() function to ignore whitespace and comments in the regex string
phoneRegex = re.compile(r'((\d{3}|\)\d{3}\))?(\s|-|\.)?\d{3}(\s|-|\.)\d{4}(\s*(ext|x|ext.)\s*\d{2,5})?)')  # The hard way, dense and hard to read with no comments
phoneRegex = re.compile(r'''(
    (\d{3}|\)\d{3}\))?            # area code
    (\s|-|\.)?                    # separator
    \d{3}                         # first 3 digits
    (\s|-|\.)                     # separator
    \d{4}                         # last 4 digits
    (\s*(ext|x|ext.)\s*\d{2,5})?  # extension
    )''', re.VERBOSE)             # note that re.VERBOSE is passed as the second argument in re.compile() here
# If you need to apply re.IGNORECASE, re.DOTALL, and re.VERBOSE on the same regex, piping is needed since re.compile() only takes a single value as a second argument
someRegexValue = re.compile('foo', re.IGNORECASE | re.DOTALL)
someRegexValue = re.compile('foo', re.IGNORECASE | re.DOTALL | re.VERBOSE)