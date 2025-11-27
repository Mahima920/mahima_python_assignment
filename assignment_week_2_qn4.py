books = {
    "Book1": 5,
    "Book2": 6,
    "Book3": 10
}

book_name = input("Enter the book name you want: ")

if book_name not in books:
    print("Unavailable")
else:
    while True:
        copies_str = input("Enter number of copies you want to buy: ")
        try:
            copies = int(copies_str)
            if copies <= 0:
                print("Please enter a positive whole number.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    available = books[book_name]

    if available == 0:
        print("Unavailable")
    elif copies <= available:
        print("Available")
    else:
        print("Partially Available")
