# Takes in the item dictionary, the desired width of the left column, and the desired width of the right column
def printPicnic(itemsDict, leftWidth, rightWidth):
    print('PICNIC ITEMS'.center(leftWidth + rightWidth, '-'))
    for k, v in itemsDict.items():
        print(k.ljust(leftWidth, '.') + str(v).rjust(rightWidth))
        
picnicItems = {'sandwiches':4, 'apples':3, 'cups':4, 'cookies':8000}
printPicnic(picnicItems, 12, 5)
printPicnic(picnicItems, 20, 6)