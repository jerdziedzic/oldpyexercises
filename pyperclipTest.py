# Need to install pyperclip module with the following command: pip install --user pyperclip
import pyperclip
print(pyperclip.copy('Hello, world!'))  # Copies to clipboard
print(pyperclip.paste())  # Pastes contents of clipboard