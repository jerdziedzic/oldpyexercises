# glob() method returns a generator object that needs to be passed to a list to view directory contents
from pathlib import Path
p = Path('C:/Users/jdzie/Desktop')

mo = p.glob('*')  # Asterisk stands for "multiple of any characters"
print(mo)
mo = list(p.glob('*'))
print(mo)
mo = list(p.glob('*.txt'))  # Pattern matching, similar to regex
print(mo)
mo = list(p.glob('project?.docx'))  # ? stands for any single character
print(mo)
mo = list(p.glob('*.?x?'))  # Combining * and ?
print(mo)

# Utilize a for loop to read the contents of the directory
p = Path('C:/Users/jdzie/Desktop')
for textFilePathObj in p.glob('*.txt'):
    print(textFilePathObj)  # Prints the Path object as a string
    # Do something with the text file
    
winDir = Path('C:/Windows')
notExistsDir = Path('C:/This/Folder/Does/Not/Exist')
calcFile = Path('C:/Windows/System32/calc.exe')
mo = winDir.exists()  # Returns True if the directory exists
print(mo)
mo = winDir.is_dir()  # Returns True if an object is a directory
print(mo)
mo = notExistsDir.exists()
print(mo)
mo = calcFile.is_file()  # Returns True if an object is a file
print(mo)
mo = calcFile.is_dir()
print(mo)