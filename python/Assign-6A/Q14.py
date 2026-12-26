class Battery:
    def __init__(self, capacity):
        self.capacity = capacity

class Mobile:
    def __init__(self, battery):
        self.battery = battery
        

    def display(self):
        print("Capacity:", self.capacity)
        print("Battery:", self.battery)

a1 = Battery(200)
b1 = Mobile("Samsung", a1)
b1.display()