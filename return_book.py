from books_data import books, issued


def return_book():
    book = input("Enter book name: ").strip().lower()

    if book not in issued:
        print("This book was not issued.")
        return

    data = issued[book]
    used_days_text = input("Enter how many days you kept the book: ")

    if not used_days_text.isdigit():
        print("Please enter a number for days.")
        return

    used_days = int(used_days_text)
    allowed_days = data["days"]
    extra = used_days - allowed_days
    fine = 0

    if extra > 0:
        if extra <= 7:
            fine = extra * 10
        elif extra <= 14:
            fine = extra * 20
        else:
            fine = extra * 60

    print("Returned by:", data["name"])
    print("Days used:", used_days)
    print("Fine: ₹", fine)

    books[book] = "available"
    del issued[book]
