# Display introductory text
print("""You enter a dark room with two doors.
Do you go through Door #1 or Door #2?""")

# User decides which door they want to go through
door = input("> ")

# Branch that occurs after going through Door #1
if door == "1":
    # Display text for giant bear and choices for dealing with it
    print("There's a giant bear here eating a cheese cake.")
    print("What do you do?")
    print("1. Take the cake.")
    print("2. Scream at the bear.")
    
    # User decides how to deal with the giant bear
    bear = input("> ")
    
    # Display results of giant bear choice
    if bear == "1":
        print("The bear eats your face off. Good job!")
    elif bear == "2":
        print("The bear eats your legs off. Good job!")
    else:
        print(f"Well, doing {bear} is probably better.")
        print("Bear runs away.")

# Branch that occurs after going through Door #2
elif door == "2":
    # Display text for Cthulhu's retina
    print("You stare into the endless abyss at Cthulhu's retina.")
    print("1. Blueberries.")
    print("2. Yellow jacket clothespins.")
    print("3. Understanding revolvers yelling melodies.")
    
    # User decides how to deal with Cthulhu's retina
    insanity = input("> ")
    
    # Display results of Cthulhu's retina choice
    if insanity == "1" or insanity == "2":
        print("Your body survives powered by a mind of jello.")
        print("Good job!")
    else:
        print("The insanity rots your eyes into a pool of muck.")
        print("Good job!")

# Handler for unexpected input        
else:
    print("You stumble around and fall on a knife and die. Good job!")