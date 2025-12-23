from pathlib import Path
import os

p = Path('C:/Users/Al/spam.txt')
print(p.anchor)  # Returns root folder of filesystem
print(p.parent)  # Returns folder containing the file
print(p.name)    # Returns the name of the file
print(p.stem)    # Returns the file's base name (no extension)
print(p.suffix)  # Returns the file's suffix (extension including the dot)
print(p.drive)   # Returns the file's drive letter

print(Path.cwd())
print(Path.cwd().parents[0])  # Returns folder on level above cwd
print(Path.cwd().parents[1])  # As index number goes up, step back one folder level

# The older os.path module can accomplish similar tasks
calcFilePath = 'C:\\Windows\\System32\\calc.exe'
mo = os.path.basename(calcFilePath)
print(mo)
mo = os.path.dirname(calcFilePath)
print(mo)
mo = os.path.split(calcFilePath)  # Returns a tuple with the basename and dirname as values
print(mo)

mo = calcFilePath.split(os.sep)  # split() string method returns a list of strings corresponding to each folder level
print(mo)

mo = os.path.getsize('C:\\Windows\System32\\calc.exe')  # Returns size of the specified file
print(mo)
mo = os.listdir('C:\\Windows\System32')  # Returns a list of filename strings in the target folder
print(mo)
totalSize = 0
for filename in os.listdir('C:\\Windows\System32'):
    totalSize = totalSize + os.path.getsize(os.path.join('C:\\Windows\System32', filename))  # Combining the two functions to get the total directory size
print(totalSize)

