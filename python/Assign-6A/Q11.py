class Engine:
     def __init__(self, power):
        self.power = power
class Car:
    def __init__(self, name, model, engine):
        self.name = name
        self.model = model
        self.engine = engine

    def display(self):
        print("Car Name:", self.name)
        print("Car Model:", self.model)
        print("Engine Power:", self.engine.power)

e = Engine("1500 CC")
c = Car("Tata", "Nexon", e)
c.display()