class book(object):
    def __init__(self, title, author):
        self.title = title
        self.author = author

def addBook(bookList):
    title = input("What is the name of the book?")
    author = input("What is the author's name?")
    bookList.append(book(title.upper(), author.title()))