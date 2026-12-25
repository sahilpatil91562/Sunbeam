def long():
    names = ["Ram", "Rahul", "Amit", "Sahil", "Priya", "Om", "Sneha", "Raj"]
    filtered_names = list(filter(lambda x: len(x) > 3, names))
    uppercase_names = list(map(str.upper, filtered_names))

    print(f"Original List : {names}")
    print(f"Filtered Names : {filtered_names}")
    print(f"Uppercase Names : {uppercase_names}")
long()