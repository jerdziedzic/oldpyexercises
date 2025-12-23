def spam(divideBy):
    try:  # Sets up an error handler
        return 42 / divideBy
    except ZeroDivisionError:  # Do this when a ZeroDivisionError occurs (based on the error code)
        print('Error: Invalid argument.')
    
print(spam(2))
print(spam(12))
print(spam(0))
print(spam(1))