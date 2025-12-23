# Display introductory text
print("Let's practice everything.")
print('You\'d need to know \'bout escapes with \\ that do:')
print('\n newlines and \t tabs.')

# Set poem variable equal to multi-line poem
poem = """
\tThe lovely world
with logic so firmly planted
cannot discern \n the needs of love
nor comprehend passion from intuition
and requires an explanation
\n\t\twhere there is none.
"""

# Display poem with header and footer
print("--------------")
print(poem)
print("--------------")

# Set five through math
five = 10 - 2 + 3 - 6
print(f"This should be five: {five}")

# Function that takes starting number, multiplies by 500 to get number of jelly beans, divides by 1000 to get number of jars, then divides
# by 100 to get the number of crates, then returns the results 
def secret_formula(started):
    jelly_beans = started * 500
    jars = jelly_beans / 1000
    crates = jars / 100
    return jelly_beans, jars, crates
    
# Set start_point equal to 10000 and call the secret_formula function
start_point = 10000
beans, jars, crates = secret_formula(start_point)

# Calls the format function to display the start_point variable; remember that this is another way to format a string
print("With a starting point of: {}".format(start_point))
# It's just like with an f"" string
print(f"We'd have {beans} beans, {jars} jars, and {crates} crates.")

# Divides start_point by 10 to get 1000
start_point = start_point / 10

# Sets formula to the results of secret_formula
print("We can also do that this way:")
formula = secret_formula(start_point)
# This is an easy way to apply a list to a format string
print("We'd have {} beans, {} jars, and {} crates.".format(*formula))