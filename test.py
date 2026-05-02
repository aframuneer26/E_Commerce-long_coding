
class Product:
    def __init__(self, pid, name, price, stock):
        self.pid = pid
        self.name = name
        self.price = price
        self.stock = stock


class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    @property
    def subtotal(self):
        return self.product.price * self.quantity


class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, product, quantity):
        for item in self.items:
            if item.product.pid == product.pid:
                item.quantity += quantity
                break
        else:
            self.items.append(CartItem(product, quantity))

    def is_empty(self):
        return len(self.items) == 0

    def total(self):
        total = 0
        for item in self.items:
            total += item.subtotal
        return total

    def clear(self):
        self.items.clear()


class Store:
    def __init__(self):
        self.products = {}
        self.cart = Cart()

    def add_product(self, product):
        self.products[product.pid] = product

    def show_products(self):
        print("\nAvailable Products:")
        for pid, product in self.products.items():
            print(f"{pid}: {product.name} - Rs.{product.price} ({product.stock} in stock)")

    def add_to_cart(self, pid, qty):
        product = self.products.get(pid)
        if not product:
            print("Invalid product ID")
            return
        if qty < 1:
            print("Quantity must be greater than zero")
            return
        if product.stock < qty:
            print("Insufficient stock")
            return
        product.stock -= qty
        self.cart.add_item(product, qty)
        print(f"Added {qty} x {product.name} to cart")

    def view_cart(self):
        print("\nCart Summary:")
        if len(self.cart.items) == 0:
            print("Cart is empty")
            return
        for item in self.cart.items:
            print(f"{item.product.name} x {item.quantity} = Rs.{item.subtotal}")
        print(f"Cart Total: Rs.{self.cart.total()}")

    def checkout(self):
        print("\nCheckout:")
        if self.cart.is_empty():
            print("Cart is empty. Add items before checkout.")
            return

        total = self.cart.total()
        print(f"Total payable: Rs.{total}")
        confirm = input("Confirm checkout? (y/n): ").strip().lower()

        if confirm == "y":
            self.cart.clear()
            print("Order placed successfully. Thank you for shopping!")
        else:
            print("Checkout cancelled")


def main():
    store = Store()
    store.add_product(Product(1, "Laptop", 50000, 5))
    store.add_product(Product(2, "Phone", 20000, 10))
    store.add_product(Product(3, "Headphones", 2500, 15))

    while True:
        print("\n1) Show Products")
        print("2) Add to Cart")
        print("3) View Cart")
        print("4) Checkout")
        print("5) Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            store.show_products()
        elif choice == "2":
            try:
                pid = int(input("Enter product ID: "))
                qty = int(input("Enter quantity: "))
                store.add_to_cart(pid, qty)
            except ValueError:
                print("Please enter numbers only")
        elif choice == "3":
            store.view_cart()
        elif choice == "4":
            store.checkout()
        elif choice == "5":
            print("Goodbye")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()



    

    




