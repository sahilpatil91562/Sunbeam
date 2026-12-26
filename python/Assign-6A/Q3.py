#Create a class Rectangle with length and width.
#Add a method to calculate and return the area
class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
        

    def print_details(self):
        print(f"length:{self.length}")
        print(f"breadth:{self.breadth}")
        print(f"Area={self.set_area()}")

    def set_area(self):
        return self.length*self.breadth

p1=Rectangle(10,10)
p1.print_details()



