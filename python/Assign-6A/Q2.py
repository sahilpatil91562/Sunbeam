#Create a class Car with attributes: brand and model.
#Add a method to display car details
class Car():
    def __init__(self,Brand:str,Model:str):
        self.Brand=Brand
        self.Model=Model

    def print_details(self):
        print(f"Brand:{self.Brand}")
        print(f"Model:{self.Model}")

    def __del__(self):
        
        print("inside del")

c1=Car("TATA","TATA PUNCH")
c2=Car("SKODA","SKODA SLAVIA")

c1.print_details()
c2.print_details()

print(f"c1={c1.__dict__}")
print(f"c2={c2.__dict__}")