# Import argv module
from sys import argv

# Unpack script and filename from command line arguments
script, filename = argv

# Open file and store in txt variable
txt = open(filename)

# Display filename and file contents
print(f"Here's your file {filename}:")
print(txt.read())

# Prompt the user for the filename again
print("Type the filename again:")
file_again = input("> ")

# Open the file that the user specified in input
txt_again = open(file_again)

# Display file contents again
print(txt_again.read())