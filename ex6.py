# Declare number of types of people and combined string
types_of_people = 10
x = f"There are {types_of_people} types of people."

# Set values of binary, do not, and combined string
binary = "binary"
do_not = "don't"
y = f"Those who know {binary} and those who {do_not}."

# Output values of both combined strings
print(x)
print(y)

# Output values of both combined strings, again, with feeling!
print(f"I said: {x}")
print(f"I also said: '{y}'")

# Evaluate whether or not the joke is hilarious
hilarious = False
joke_evaluation = "Isn't that joke so funny?! {}"

# Output results of joke evaluation
print(joke_evaluation.format(hilarious))

# Declare both parts of combination string
w = "This is the left side of..."
e = "a string with a right side."

# Concatenate both parts of combined string
print(w + e)