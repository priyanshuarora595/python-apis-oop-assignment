# TODO:
# Extend Book with a "private" discount attribute _discount (default=0.1)
# Add getter/setter for discount with validation (0.0 <= discount <= 0.9)
# Add method get_price_after_discount() -> price*(1-discount)
# Demonstrate setting discount via setter and print the discounted price.

class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def get_details(self):
        return f"Title: {self.title}, Author: {self.author}, Price: {self.price}"

    def set_discount(self, discount=0.1):
        if 0.0 <= discount <= 0.9:
            self._discount = discount
        else:
            raise ValueError("Invalid discount. Please set a discount between 0.0 and 0.9.")

    def get_price_after_discount(self):
        return self.price * (1 - self._discount)

if __name__ == "__main__":
    # demo
    book = Book("1984", "George Orwell", 9.99)
    book.set_discount(0.2)
    print(book.get_details())
    print(f"Discounted Price: {book.get_price_after_discount()}")
