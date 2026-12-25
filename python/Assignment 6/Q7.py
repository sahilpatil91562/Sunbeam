def upper():
    names = ["rahul", "amit", "sahil", "priya", "sneha"]
    uppercase_names = list(map(str.upper, names))

    print(f"Original List : {names}")
    print(f"Uppercase List : {uppercase_names}")
upper()