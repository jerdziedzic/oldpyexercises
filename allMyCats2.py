# Improved version of allMyCats1.py using lists for UNLIMITED CAT-PACITY
catNames = []  # Declare an empty list that gets appended during the main loop
while True:
    
    print('Enter the name of cat ' + str(len(catNames) + 1) + ' (Or enter nothing to stop.):')  # Gets the next available index number by checking the list length
    name = input()
    
    # Break the main loop if a blank value is entered, ending the program
    if name == '':
        break
    
    # Add a new value to the list
    catNames = catNames + [name]
    
    # Display the current list of cats, then return to the top of the main loop
    print('The cat names are:')
    for name in catNames:
        print(' ' + name)