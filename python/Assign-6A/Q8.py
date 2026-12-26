class Temp():
    def __init__(self,celsius):
        self.celsius=celsius
        self.farhenheit=0

    def set_farhenheit(self):
        self.farhenheit=(self.celsius*(9/5))+32

    def print_details(self):
        print(f"Celsius:{self.celsius}")
        print(f"Farhenheit:{self.farhenheit}")

t1=Temp(30)
t1.set_farhenheit()
t1.print_details()