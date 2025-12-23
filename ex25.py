# Type help(ex25) or help (ex25.break_words) from command line to show documentation comments

# Calls split function to extract individual words from a sentence
def break_words(stuff):
    """This function will break up words for us."""
    words = stuff.split(' ')
    return words

# Calls sorted function to sort words in alphabetical order    
def sort_words(words):
    """Sorts the words."""
    return sorted(words)

# Pops the first word (removes from the array and shifts remaining members over) and displays it
def print_first_word(words):
    """Prints the first word after popping it off."""
    word = words.pop(0)
    print(word)

# Pops the last word (removes from the array and shifts remaining members over) and displays it    
def print_last_word(words):
    """Prints the last word after popping it off."""
    word = words.pop(-1)
    print(word)
    
# Calls break_words to extract individual words from a sentence, then sort_words to sort them alphabetically
def sort_sentence(sentence):
    """Takes in a full sentence and returns the sorted words."""
    words = break_words(sentence)
    return sort_words(words)
    
# Calls break_words to extract individual words from a sentence, then print_first_word and print_last_word to pop and display the first and last words
def print_first_and_last(sentence):
    """Prints the first and last words of the sentence."""
    words = break_words(sentence)
    print_first_word(words)
    print_last_word(words)
    
# Like the above, but sorting first
def print_first_and_last_sorted(sentence):
    """Sorts the words then prints the first and last one."""
    words = sort_sentence(sentence)
    print_first_word(words)
    print_last_word(words)