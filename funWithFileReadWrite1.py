from pathlib import Path  # Allows Python to use the correct filename slash depending on operating system
mo = Path('spam', 'bacon', 'eggs')
print(mo)
mo = str(Path('spam', 'bacon', 'eggs'))
print(mo)

myFiles = ['accounts.txt', 'details.csv', 'invite.docx']
for filename in myFiles:
    print(Path(r'C:\Users\Al', filename))  # Problematic, since backslashes separate folders in Windows but can be part of filenames in Linux
    
mo = Path('spam') / 'bacon' / 'eggs'  # / can be used to concatenate Path objects and strings
print(mo)

homeFolder = r'C:\Users\Al'
subFolder = 'spam'
print(homeFolder + '\\' + subFolder)  # Would only work in Windows because of the explicit backslash

# A better version of the above that works across operating systems
homeFolder = Path('C:/Users/Al')
subFolder = Path('spam')
mo = (homeFolder / subFolder)
print(str(mo))

# Import the os module to be able to perform file functions
import os
print(Path.cwd())  # Displays the current working directory
os.chdir('C:\\Windows\\System32')
print(Path.cwd())
# os.chdir('C:/ThisFolderDoesNotExist')  # This would produce a FileNotFound error because the directory does not exist

mo = Path.home()  # Gets the path to the current user's home folder
print(mo)

os.makedirs('C:\\delicious\walnut\waffles')  # makedirs() function to create a directory
Path(r'C:\Users\jdzie\Spam').mkdir()  # Alternative to makedirs(), can only create one folder (this would fail if C:\Users\jdzie doesn't exist)
