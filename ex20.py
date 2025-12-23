# Import argv module
from sys import argv

# Unpack script name and input filename from argv
script, input_file = argv

# Displays the contents of an entire input file
def print_all(f):
    print(f.read())

# Moves file read location to the start of the input file    
def rewind(f):
    f.seek(0)

# Display a single line of the input file based on current line number  
def print_a_line(line_count, f):
    print(line_count, f.readline())

# Set current_file equal to the contents of the input file
current_file = open(input_file)

print ("First, let's print the whole file:\n")

# Call print_all to print file contents
print_all(current_file)

print("Now, let's rewind, kind of like a tape.")

# Call rewind to set read location to the start of the input file
rewind(current_file)

print("Let's print three lines:")

# Display the first line of the input file
current_line = 1
print_a_line(current_line, current_file)

# Increment the current_line counter to 2 and display the second line of the input file
current_line += 1
print_a_line(current_line, current_file)

# Increment the current_line counter to 3 and display the third line of the input file
current_line += 1
print_a_line(current_line, current_file)
