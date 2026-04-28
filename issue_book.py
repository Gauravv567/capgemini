from books_data import books, issued


def issue_book():
    name = input("Enter your name: ")
    book = input("Enter book name: ").strip().lower()
    days_text = input("For how many days do you want it: ")

    if not days_text.isdigit():
        print("Please enter a number for days.")
        return

    days = int(days_text)

    if book in books and books[book] == "available":
        books[book] = "issued"
        issued[book] = {
            "name": name,
            "days": days,
        }
        print("Book issued successfully!")
    else:
        print("Book is not available or not in the library.")
