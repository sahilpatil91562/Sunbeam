class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def calculate_total(self):
        total = 0
        for item in self.items:
            total = total + item.price
        return total



item1 = Item("Laptop", 50000)
item2 = Item("Mouse", 500)
item3 = Item("Keyboard", 1000)


cart = Cart()


cart.add_item(item1)
cart.add_item(item2)
cart.add_item(item3)


print("Total Price:", cart.calculate_total())