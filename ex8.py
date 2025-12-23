# Declare the formatter variable for some nefarious purpose
formatter = "{} {} {} {}"

# Print 1, 2, 3, 4 according to the above format
print(formatter.format(1, 2, 3, 4))
# Print one two three four according to the above format
print(formatter.format("one", "two", "three", "four"))
# Print Trues and Falses according to the above format
print(formatter.format(True, False, False, True))
# Print the formatter string itself four times
print(formatter.format(formatter, formatter, formatter, formatter))
# Print the following four lines as a single line
print(formatter.format(
    "Try your",
    "Own text here",
    "Maybe a poem",
    "Or a song about fear"
))