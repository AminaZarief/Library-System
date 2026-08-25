from typing import List
from utils import print_menu

class Book:

    def __init__(self, id, name, qnt, borrowed_books = 0) :
        self.id = id
        self.name = name
        self.qnt = qnt
        self.borrowed_books = borrowed_books

    def __repr__(self):
        return f'book name: {self.name}          - id: {self.id} - total quantity {self.qnt} - total borrowed {self.borrowed_books} '

class User:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.borrowed_books: List[Book] = []
    def __repr__(self):
            line1 = f'user name: {self.name}          - id: {self.id} \n'
            line2 = f' {"borrowed books" if len(self.borrowed_books)> 0 else ""}\n'
            line3 = '\n'.join([str(book) for book in self.borrowed_books])

            return line1 + line2 + line3


class Library:
    def __init__(self):
        self.books: List[Book] = []  # list[books]
        self.users: List[User] = []
        

    def add_book(self):
        print('Enter book info: ')
        book_name = input('Book name: ')
        book_id = input('Book id: ')
        book_qnt = input('Book quantity: ')

        book = Book(book_id,book_name, book_qnt) 
        self.books.append(book)

    def add_user(self):
        print('Enter user info: ')
        user_name = input('User name: ')
        user_id = input('User id: ')

        user = User(user_id, user_name) 
        self.users.append(user)

    def print_books(self):
        for book in self.books:
            print(book)

    def print_users(self):
        for user in self.users:
            print(user)

    def print_books_prefix(self):
        prefix = input('Enter your prefix: ')
        found = False
        for book in self.books:
            if book.name.startswith(prefix):
                found = True
                print(book)

        if not found:
            print('no book with this prefix')

    def borrow_book(self):
        print('Enter user name and book name')
        user_name = input('Enter user name: ')
        found = False
        user_idx = None
        for idx, user in enumerate(self.users):
            if user_name == user.name  :
                user_idx = idx
                found = True
                break
        if not found:
            print('invalid user name')

        book_name = input('Enter book name: ')
        for book in self.books:
            if book_name == book.name:



                if book.qnt > 0:
                    book.qnt -= 1 
                    # add book to user borrowed books
                    self.users[user_idx].borrowed_books.append(book)
                    book.borrowed_books += 1
                else:
                    print('no enough copies')
        

    def return_book(self):
        print('Enter user name and book name')
        user_name = input('Enter user name: ')
        found = False
        user_idx = None
        book_idx = None
        for idx, user in enumerate(self.users):
            if user_name == user.name  :
                user_idx = idx
                found = True
        if not found:
            print('invalid user name')

        book_name = input('Enter book name: ')
        for idx, book in enumerate(self.books):
            if book_name == book.name:
                book_idx = idx
                break

        for book in self.users[user_idx].borrowed_books:
            if book_name == book.name:
                self.books[book_idx].qnt += 1
                self.books[book_idx].borrowed_books -= 1
                self.users[user_idx].borrowed_books.remove(book)
                break


    def print_users_borrowed_books(self):
        book_name = input('Enter book name: ')
        for user in self.users:
            for book in user.borrowed_books:
                if book.name == book_name:
                    print(f'User name: {user.name}       - id: {user.id} has borrowed {book.name}')




                





                
        





        


    

       

if __name__ == '__main__':
    from test_data import users, books
    library = Library()
    library.books = books 
    library.users = users
    while True:
        inp = print_menu()
        if inp == 1:
            library.add_book()
        elif inp == 2:
            library.print_books()
        elif inp == 3:
            library.print_books_prefix()
        elif inp == 4:
            library.add_user()
        elif inp == 5:
            library.borrow_book()
        elif inp == 6:
            library.return_book()
        elif inp == 7:
            library.print_users_borrowed_books()
        elif inp == 8:
            library.print_users()
    


