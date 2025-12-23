# Declare variables for number of people, cats, and dogs
people = 20
cats = 30
dogs = 15


# Display results of < and > comparisons between numbers of people and cats
if people < cats:
    print("Too many cats! The world is doomed!")

if people > cats:
    print("Not many cats! The world is saved!")

# Display results of < and > comparisons between numbers of people and dogs
if people < dogs:
    print("The world is drooled on!")
    
if people > dogs:
    print("The world is dry!")
    
# Set number of dogs equal to its current value plus 5
dogs += 5

# Display results of <= and >= comparisons between numbers of people and dogs
if people >= dogs:
    print("People are greater than or equal to dogs.")

if people <= dogs:
    print("People are less than or equal to dogs.")

# Display results of equality comparison between number of people and dogs
if people == dogs:
    print("People are dogs.")    