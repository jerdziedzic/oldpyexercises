# Declare variables for numbers of people, cars, and trucks
people = 30
cars = 40
trucks = 15

# Perform > comparison between cars and people, print if true. If not, perform < comparison. If not, execute last block.
if cars > people:
    print("We should take the cars.")
elif cars < people:
    print("We should not take the cars.")
else:
    print("We can't decide.")
    
# Perform > comparison between trucks and cars, print if true. If not, perform < comparison. If not, execute last block.
if trucks > cars:
    print("That's too many trucks.")
elif trucks < cars:
    print("Maybe we could take the trucks.")
else:
    print("We still can't decide.")

# Perform > comparison between people and cars, print if true. If not, execute second block.    
if people > trucks:
    print("Alright, let's just take the trucks.")
else:
    print("Fine, let's stay home then.")
