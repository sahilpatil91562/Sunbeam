class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Order:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        total = 0
        for product in self.products:
            total = total + product.price
        return total

p1 = Product("Laptop", 50000)
p2 = Product("Mouse", 500)
p3 = Product("Keyboard", 1000)

o = Order()

o.add_product(p1)
o.add_product(p2)
o.add_product(p3)

print("Total Order Amount:", o.calculate_total())