def isPhoneNumber(text):
    
    # Checks to see if the string is exactly 12 characters
    if len(text) != 12:
        return False
        
    # Checks whether the area code is three digits
    for i in range(0,3):
        if not text[i].isdecimal():
            return False
    
    # Checks whether the fourth character is a hyphen
    if text[3] != '-':
        return False
    
    # Checks for the next three numeric characters
    for i in range(4, 7):
        if not text[i].isdecimal():
            return False
    
    # Checks whether the eighth character is a hyphen
    if text[7] != '-':
        return False
    
    # Check for the last four numeric characters
    for i in range(8, 12):
        if not text[i].isdecimal():
            return False
            
    return True
    
print('Is 415-555-4242 a phone number?')
print(isPhoneNumber('415-555-4242'))
print('Is Moshi Moshi a phone number?')
print(isPhoneNumber('Moshi Moshi'))

message = 'Call me at 415-555-1011 tomorrow. 415-555-9999 is my office.'
for i in range(len(message)):
    chunk = message[i:i+12]  # Passes through the string in 12-character chunks
    if isPhoneNumber(chunk):  # If any chunk is a phone number, print it
        print('Phone number found: ' + chunk)
print('Done')