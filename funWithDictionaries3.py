picnicItems = {'apples': 5, 'cups': 2}
print('I am bringing ' + str(picnicItems.get('cups', 0)) + ' cups.')  # get() retreives the eggs value because it exists
print('I am bringing ' + str(picnicItems.get('eggs', 0)) + ' eggs.')  # get() uses the fallback value of 0 (defined after the comma) because eggs does not exist
# print('I am bringing ' + str(picnicItems['eggs']) + ' eggs.')  # This would generate a KeyError because get() is not being used and eggs doesn't exist

spam = {'name': 'Pooka', 'age': 5}
print(spam.setdefault('color', 'black'))  # setdefault() checks for a key value, and if it doesn't exist, sets it to 'black'
print(spam)
print(spam.setdefault('color', 'white'))  # setdefault() does nothing because the key value was set previously
print(spam)