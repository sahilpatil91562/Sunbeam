class Calculator:
    def add(self,a,b):
        return a+b
    def sub(self,a,b):
        return a-b
    def mult(self,a,b):
        return a*b
    def div(self,a,b):
        return a/b
        
c = Calculator()

print("Addition:", c.add(10,10))
print("Subtraction:", c.sub(10,10))
print("Multiplication:", c.mult(10,10))
print("Division:", c.div(10,10))