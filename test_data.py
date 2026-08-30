from lib_sys import Book, User

books = []
users = []

for i in range(10):
    user = User(f"e{i + 1}x", f"U{i + 1}")
    users.append(user)


for i in range(10):
    book = Book(f"e{i + 1}x", f"B{i + 1}", i + 1, 0)
    books.append(book)

for i in range(5):
    book = Book(f"e{i + 1}x", f"dd{i + 1}", i + 1, 0)
    books.append(book)
