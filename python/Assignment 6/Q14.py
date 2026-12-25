def string():
    names = ["Ram", "Rahul", "Amit", "Sahil", "Priya", "Sneha", "Om"]
    result = list(filter(lambda x: len(x) > 4, names))

    print(f"Original List : {names}")
    print(f"Filtered List : {result}")
string()