

class Circle:
    def __init__(self,radius):
        self.radius=radius
        
        

    def print_details(self):
        print(f"Radius:{self.radius}")
        print(f"Area={self.set_area()}")

    def set_area(self):
        return 2*3.14*self.radius

p1=Circle(10)
p1.print_details()



