from pathlib import Path

p = Path('spam.txt')  # Specifies path to the file to work with (text only)
mo = p.write_text('Hello, world!')  # Writes to the text file and returns the number of characters written
print(mo)
mo = p.read_text()  # Returns a string of the contents of a text file
print(mo)

helloFile = open(Path.home() / 'hello.txt')  # Returns file object (file must already exist in home folder)
print(helloFile)