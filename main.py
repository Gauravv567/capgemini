from show_books import show_books
from issue_book import issue_book
from return_book import return_book


def main():
    while True:
        print("\n--- Library Menu ---")
        print("1. Show Books")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            show_books()
        elif choice == "2":
            issue_book()
        elif choice == "3":
            return_book()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
