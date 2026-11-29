
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock


class ShoppingCart:
    def __init__(self):
        self.cart = {}

    def add_product(self, product, quantity):
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        if quantity > product.stock:
            print("Not enough stock available.")
            return

        if product.name in self.cart:
            current_quantity = self.cart[product.name]["quantity"]

            if current_quantity + quantity > product.stock:
                print("Not enough stock available.")
                return

            self.cart[product.name]["quantity"] += quantity
        else:
            self.cart[product.name] = {
                "price": product.price,
                "quantity": quantity
            }

        product.stock -= quantity
        print(f"{quantity} {product.name}(s) added to cart.")

    def remove_product(self, name, products):
        if name in self.cart:
            quantity = self.cart[name]["quantity"]

            for product in products:
                if product.name == name:
                    product.stock += quantity
                    break

            del self.cart[name]
            print(f"{name} removed from cart.")
        else:
            print("Product not found in cart.")

    def display_cart(self):
        print("\n--- Shopping Cart ---")

        if not self.cart:
            print("Your cart is empty.")
            return

        total = 0

        for name, item in self.cart.items():
            subtotal = item["price"] * item["quantity"]
            total += subtotal

            print(f"{name} | Quantity: {item['quantity']} | Subtotal: {subtotal:.2f}")

        print(f"Total Price: {total:.2f}")


products = [
    Product("Laptop", 50000, 5),
    Product("Mouse", 500, 10),
    Product("Keyboard", 1500, 8),
    Product("Headphones", 2000, 6)
]

cart = ShoppingCart()

while True:
    print("\n=== Online Shopping Cart System ===")
    print("1. View Products")
    print("2. Add Product to Cart")
    print("3. Remove Product from Cart")
    print("4. View Cart")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\n--- Available Products ---")
        for product in products:
            print(f"{product.name} | Price: {product.price:.2f} | Stock: {product.stock}")

    elif choice == "2":
        name = input("Enter product name: ")

        selected_product = None

        for product in products:
            if product.name.lower() == name.lower():
                selected_product = product
                break

        if selected_product:
            try:
                quantity = int(input("Enter quantity: "))
                cart.add_product(selected_product, quantity)
            except ValueError:
                print("Invalid quantity. Enter a whole number.")
        else:
            print("Invalid product selection.")

    elif choice == "3":
        name = input("Enter product name to remove: ")
        cart.remove_product(name, products)

    elif choice == "4":
        cart.display_cart()

    elif choice == "5":
        print("Exiting Shopping Cart System.")
        break

    else:
        print("Invalid choice. Please try again.")
