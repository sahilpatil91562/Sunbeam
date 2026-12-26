#Create a class Person with attributes: name and age.
#Create an object and print its details.
class Person():
   pass
p1=Person()
setattr(p1,"Name","Sahil")
setattr(p1,"Age",20)
print(f"Values in the p1 project:{p1.__dict__}")
