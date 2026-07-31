class Product:
    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.price = price


class Cart:
    def __init__(self):
        self.items = []

    def add_product(self, product, quantity):
        self.items.append((product, quantity))
        print("Product Added Successfully!")

    def remove_product(self, pid):
        for item in self.items:
            if item[0].pid == pid:
                self.items.remove(item)
                print("Product Removed Successfully!")
                return
        print("Product Not Found!")

    def view_cart(self):
        if len(self.items) == 0:
            print("Cart is Empty!")
            return

        total = 0
        print("\n------ CART ------")
        print("ID\tName\tQty\tPrice\tTotal")
        for product, qty in self.items:
            amount = product.price * qty
            total += amount
            print(product.pid, "\t", product.name, "\t", qty, "\t", product.price, "\t", amount)
        print("-------------------------")
        print("Grand Total =", total)

    def checkout(self):
        if len(self.items) == 0:
            print("Cart is Empty!")
            return

        total = sum(product.price * qty for product, qty in self.items)

        if total >= 5000:
            discount = total * 0.10
        elif total >= 2000:
            discount = total * 0.05
        else:
            discount = 0

        final = total - discount

        print("\n----- BILL -----")
        print("Total Amount :", total)
        print("Discount :", discount)
        print("Final Amount :", final)
        print("Order Placed Successfully!")
        self.items.clear()


products = [
    Product(101, "Laptop", 50000),
    Product(102, "Mobile", 20000),
    Product(103, "Headphones", 2000),
    Product(104, "Mouse", 800),
    Product(105, "Keyboard", 1500)
]

cart = Cart()

while True:
    print("\n===== ONLINE SHOPPING CART =====")
    print("1. Display Products")
    print("2. Add Product to Cart")
    print("3. Remove Product")
    print("4. View Cart")
    print("5. Checkout")
    print("6. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        print("\nAvailable Products")
        print("ID\tName\t\tPrice")
        for p in products:
            print(p.pid, "\t", p.name, "\t", p.price)

    elif choice == 2:
        pid = int(input("Enter Product ID: "))
        qty = int(input("Enter Quantity: "))
        found = False
        for p in products:
            if p.pid == pid:
                cart.add_product(p, qty)
                found = True
                break
        if not found:
            print("Invalid Product ID!")

    elif choice == 3:
        pid = int(input("Enter Product ID to Remove: "))
        cart.remove_product(pid)

    elif choice == 4:
        cart.view_cart()

    elif choice == 5:
        cart.checkout()

    elif choice == 6:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")