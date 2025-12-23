import pyinputplus as pyip

# Setting the blank keyword argument to True to allow blank input
response = pyip.inputNum('Enter num: ')  # Does not allow a blank value
print(response)
response = pyip.inputNum(blank = True)  # Allows a blank value
print(response)

# limit to limit number of tries, timeout to limit amount of time allowed for a response, and default to default to a value instead of producing an error
response = pyip.inputNum(limit = 2)  # If there are two failed tries, the program will produce a RetryLimitException error
print(response)
response = pyip.inputNum(timeout = 10)  # Gives an error if it takes more than 10 seconds for a response
print(response)
response = pyip.inputNum(limit = 2, default = 'N/A') 
print(response)

# Using allowRegexes and blockRegexes to match patterns and either allow or block that input
response = pyip.inputNum(allowRegexes = [r'(I|V|X|L|C|D|M)+', r'zero'])  # Match capitalized roman numerals
print(response)
response = pyip.inputNum(allowRegexes = [r'(i|v|x|l|c|d|m)+', r'zero'])  # Match lowercase roman numerals
print(response)
response = pyip.inputNum(blockRegexes = [r'[02468]$'])  # Displays "This response is invalid." if input matches the regex
print(response)

# If you specify both allowRegexes and blockRegexes, the allow list overrides the block list
response = pyip.inputStr(allowRegexes = [r'caterpillar', 'category'], blockRegexes = [r'cat'])  # Allows caterpillar and category, but blocks anything else with cat in it
print(response)

# Creating a custom validation function with inputCustom()
def addsUpToTen(numbers):
    numbersList = list(numbers)
    for i, digit in enumerate(numbersList):
        numbersList[i] = int(digit)
    if sum(numbersList != 10):
        raise Exception('The digits must add up to 10, not %s.' %(sum(numbersList)))
    return int(numbers)  # Return an int form of numbers
    
response = pyip.inputCustom(addsUpToTen)  # No parenthesis after addsUpToTen here