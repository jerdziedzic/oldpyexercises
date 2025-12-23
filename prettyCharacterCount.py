import pprint

message = 'It was a bright cold day in April, and the clocks were striking thirteen.'
count = {}

for character in message:
    count.setdefault(character, 0)  # Ensures the key is in the count dictionary
    count[character] = count[character] + 1  # Increments the count for a character if it is found
    
pprint.pprint(count)