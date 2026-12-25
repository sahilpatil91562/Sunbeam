def empty():
    names = ["Rahul", "", "Amit", "Sahil", "", "Priya", "Sneha", "", "Ram", "Raj"]
    result = list(filter(None, names))

    print(f"Original List : {names}")
    print(f"Updated List : {result}")
empty()