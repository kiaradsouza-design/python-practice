class Item:
    def __init__(
        self,
        title = str,
        author = str,
        is_borrowed = False,
    ):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed= False


class Book(Item):
    def __init__(
        self,
        title = str,
        author = str ,
        is_borrowed=False,
    ):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed


def borrowbook(self):
    self.is_borrowed = False
    if self.is_borrowed == False:
        print("Book is borrowed")
    else:
        print("Book is borrowed")


def returnbook(self):
    self.is_borrowed = False
    if self.is_borrowed == False:
        print("Book is returned")
    else:
        print("Book is returned")


book1 = Book ("Harry Potter", "J.K Rowling", is_borrowed= False)
book2 = Book ("Little Women", "Louisa May ALcott", is_borrowed = True)
book3 = Book ("Dork Diaries", "Rachel Renee Russel" , is_borrowed = False)


