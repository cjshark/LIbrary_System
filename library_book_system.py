class Book:
    def __init__(self, title, author, publication_year):
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self.available = True

    def is_available(self):
        return self.available

    def borrow_book(self):
        if self.is_available():
            self.available = False
            print(f"\nYou have successfully borrowed '{self.title}'.")
        else:
            print(f"\nSorry, '{self.title}' is currently not available.")

    def return_book(self):
        if not self.is_available():
            self.available = True
            print(f"\nYou have successfully returned '{self.title}'.")
        else:
            print(f"\n'{self.title}' was not borrowed.")

    def display_info(self):
        status = "Available" if self.is_available() else "Not available"
        print(f"Title: {self.title:20} | Author: {self.author:15} | Status: {status}")


def find_book(library, title):
    for book in library:
        if book.title.lower() == title.lower():
            return book
    return None

def main():
    library_storage = [] 
    print("=== Library Book Management System ===")

    while True:
        print("\n--- MAIN MENU ---")
        print("1. Add a New Book to Library")
        print("2. Borrow a Book")
        print("3. Return a Book")
        print("4. Display All Books")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            t = input("Enter title: ")
            a = input("Enter author: ")
            y = input("Enter year: ")
            new_book = Book(t, a, y)
            library_storage.append(new_book) 
            print(f"Added '{t}' to the library.")

        elif choice == "2":
            search_title = input("Enter the title of the book to borrow: ")
            book = find_book(library_storage, search_title)
            if book:
                book.borrow_book()
                book.display_info()
            else:
                print("Book not found in library.")

        elif choice == "3":
            search_title = input("Enter the title of the book to return: ")
            book = find_book(library_storage, search_title)
            if book:
                book.return_book()
                book.display_info() 
            else:
                print("Book not found in library.")

        elif choice == "4":
            print("\n--- Current Library Inventory ---")
            if not library_storage:
                print("The library is empty.")
            for book in library_storage:
                book.display_info()

        elif choice == "5":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")
            continue

    
        while True:
            print("\nWould you like to perform another transaction? (y/n)")
            choice_exit = input("Enter 'y' for Main Menu or 'n' to Exit: ").strip().lower()
            
            if choice_exit == "y":
                break 
            elif choice_exit == "n":
                print("Thank you for using the system. Goodbye!")
                return
            else:
                print("Invalid input. Please enter 'y' or 'n'.")

if __name__ == "__main__":
    main()