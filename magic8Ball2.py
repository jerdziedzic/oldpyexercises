import random  # Import module for random numbers

# Python is able to declare list items even on multiple lines since it's waiting only for the closing ]
messages = ['It is certain',
    'It is decidedly so',
    'Yes definitely',
    'Reply hazy try again',
    'Ask again later',
    'Concentrate and ask again',
    'My reply is no',
    'Outlook not so good',
    'Very doubtful']
    
print(messages[random.randint(0, len(messages) - 1)])  # Expandable so the program can adapt if list values are added or removed