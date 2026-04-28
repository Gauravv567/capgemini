from books_data import books


def show_books():
    print("\nBooks List:")
    for book, status in books.items():
        print(" -", book.title(), ":", status)
