username = "scurvyj"
password = "poopmouth"
userInput = input("What is your username? ")
if userInput == username:
    userInput = input("Password? ")
    if userInput == password:
        print ("Welcome!")
    else:
        print ("That's the wrong password.")
elif userInput.lower() == "rolf":
    print ("There is no room on this computer for Rolf.")
else:
    print ("You entered the incorrect username.")