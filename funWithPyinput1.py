# The PyInputPlus module has methods for input validation
# inputStr(): same as input() but with generic PyInputPlus features; can also pass a custom validation function to it
# inputNum(): ensures it's a number and returns int or float
# inputChoice(): ensures the user enters one of the provided choices
# inputMenu(): similar to inputChoice but provides menu with numbered or lettered options
# inputDatetime(): ensures the user enters date and time
# inputYesNo(): ensures user enters yes/no
# inputBool(): ensures user enters a boolean, returns a True or False
# inputEmail(): ensures the user enters a valid email address
# inputFilepath(): ensures the user enters a file path, can optionally check to ensure it exists
# inputPassword(): displays * characters as the user types to obscure information (passwords, etc.)

import pyinputplus as pyip  # the as statement lets us use an alias for a module as a shorthand

response = pyip.inputNum()  # Waits for input to be entered, repeats if incorrect or returns number if correct
print(response)

# inputInt gives the standard error checking
response = input('Enter a number: ')  # Standard input without error checking
print(response)
response = pyip.inputInt(prompt = 'Enter a number: ')  # Using pyInputPlus provides error checking
print(response)

# Using min, greaterThan, and lessThan to limit a range of values
response = pyip.inputNum('Enter num: ', min = 4)  # Optional min keyword argument, only takes numbers >= 4
print(response)
response = pyip.inputNum('Enter num: ', greaterThan = 4)  # Optional greaterThan keyword argument, only takes numbers > 4
print(response)
response = pyip.inputNum('>', min = 4, lessThan = 6)  # Combine min with lessThan keyword argument will only take 4 or 5
print(response)