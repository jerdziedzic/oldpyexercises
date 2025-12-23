# Import argv and exists modules
from sys import argv
from os.path import exists

# Unpack script, source, and destination file from command line
script, from_file, to_file = argv

# Display source and destination file
print(f"Copying from {from_file} to {to_file}")

# We could do these two on one line, how?
in_file = open(from_file); indata = in_file.read()

# Display length of the input file in bytes
print(f"The input file is {len(indata)} bytes long")

# Checks whether or not destination file exists, prompts user to continue
print(f"Does the output file exist? {exists(to_file)}")
print("Ready, hit RETURN to continue, CTRL-C to abort.")
input()

# Opens output file for write and writes the contents of the input file to it
out_file = open(to_file, 'w')
out_file.write(indata)

# Indicate that the operation is completed
print("Alright, all done.")

# Close input and output files
out_file.close()
in_file.close()