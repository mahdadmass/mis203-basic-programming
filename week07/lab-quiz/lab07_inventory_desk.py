class Book:
    def __init__(self, title, price, stock):
        self.title = title
        self.price = price
        self.stock = stock

    def sell(self, qty):
        if qty <= 0:
            print("Quantity must be greater than zero.")
        elif qty <= self.stock:
            self.stock -= qty
            print(f"Sold {qty}. Remaining stock: {self.stock}")
        else:
            print("Not enought stock. Avaible:{self.stock}")

    def restock(self, qty):
        if qty <= 0:
            print("Quantity must be greather than zero.")
        else:
            self.stock += qty
            print(f"New stock: {self.stock}")

    def info(self):
        return f"{self.stock} | Price: {self.price} | Stock: {self.stock}"


books = {
    "B01": Book("Animal Farm", 250, 10),
    "B02": Book("Atomic Habits", 180, 5),
    "B03": Book("1984", 150, 8),
}

while True:
    cmd = input("Command (stock / sell / restock / report / quit): ").strip().lower()

    if cmd == "quit":
        break
    elif cmd == "stock":
        code = input("Book code: ").strip().upper()
        if code in books:
            print(code, books[code].info())
        else:
            print("Book not found.")
    elif cmd == "sell":
        code = input("Book code: ").strip().upper()
        if code in books:
            qty = int(input("Quantity to sell: "))
            books[code].sell(qty)
        else:
            print("Book not found.")
    elif cmd == "restock":
        code = input("Book code: ").strip().upper()
        if code in books:
            qty = int(input("Quantity to add: "))
            books[code].restock(qty)
        else:
            print("Book not found.")
    elif cmd == "report":
        for code, book in books.items():
            print(code, book.info())
    else:
        print("Invalid command.")
