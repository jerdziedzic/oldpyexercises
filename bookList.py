bookList = []
running = True

def addBook(bList):
    userInput = input("Enter the name of the book: \n")
    bookList.append(userInput)
    
def listBooks(listOfBooks):
    if not bookList:
        print ("The list is empty!\n")
    else:
        for i in listOfBooks:
            print ("%s\n" %i)

while running == True:
    userInput = input("Book List v.1\nType \"add\" to add a book, \"list\" to list the books, or \"exit\" to exit the program: ")
    if userInput.lower() == "add":
        addBook(bookList)
    elif userInput.lower() == "list":
        listBooks(bookList)
    elif userInput.lower() == "exit":
        running = False
    else:
        print ("The command was invalid!\n")