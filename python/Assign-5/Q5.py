# Create a set of fruits
def fruit():
     fruits = {"Apple", "Banana", "Mango", "Orange"}
     print(f"Original Fruits : {fruits}")
     fruits.add("Grapes")
     fruits.add("Pineapple")
     fruits.add("Watermelon")
     print(f"After Adding Fruits : {fruits}")

     fruits.remove("Banana")
     fruits.remove("Orange")
     print(f"After Removing Fruits : {fruits}")
fruit()