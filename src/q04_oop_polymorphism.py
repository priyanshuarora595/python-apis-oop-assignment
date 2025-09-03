# TODO:
# Implement print_details(obj) that works for both Book and EBook (duck typing)
# Create a list [Book(...), EBook(...), ...] and iterate to print details.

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

class EBook(Book):
    def __init__(self, title, author, price, file_size):
        super().__init__(title, author, price)
        self.file_size = file_size

    def get_details(self):
        return f"Title: {self.title}, Author: {self.author}, Price: {self.price}, File Size: {self.file_size}MB"

def print_details(obj):
    print(obj.get_details())
    print(f"Discounted Price: {obj.get_price_after_discount()}")

if __name__ == "__main__":
    # demo
    items = [
        Book("1984", "George Orwell", 9.99),
        EBook("Digital Fortress", "Dan Brown", 14.99, 2.5)
    ]

    for item in items:
        item.set_discount(0.1)
        print_details(item)
