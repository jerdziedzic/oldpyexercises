import os
from pathlib import Path  # Always do this when working with file paths
mo = Path.cwd()  # Returns current working directory (cwd)
print(mo)
mo = Path.cwd().is_absolute()  # Returns boolean based on whether path is absolute (in this case, True)
print(mo)
mo = Path('spam/bacon/eggs').is_absolute()
print(mo)

mo = Path('my/relative/path')
print(mo)
mo = Path.cwd() / Path('my/relative/path')  # The / syntax converts a relative path into an absolute path
print(mo)

mo = Path('my/relative/path')
print(mo)
mo = Path.home() / Path('my/relative/path')  # Gets an absolute path starting from the home dir instead of the cwd
print(mo)

# os.path.abspath(path) returns the absolute path as a string
mo = os.path.abspath('.')
print(mo)
mo = os.path.abspath('.\\Scripts')
print(mo)

# os.path.isabs(path) returns True if the target is an absolute path and False if it's a relative path
mo = os.path.isabs('.')
print(mo)
mo = os.path.isabs(os.path.abspath('.'))
print(mo)

# os.path.relpath(path, start) returns a string of a relative path from the start path to the path (defaults to cwd)
mo = os.path.relpath('C:\Windows', "C:\\")
print(mo)
mo = os.path.relpath('C:\Windows', "C:\spam\eggs")
print(mo)