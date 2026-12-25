def greater():
    numbers = [1, 5, 10, 12, 15, 20, 25, 30, 35, 40]
    filtered_numbers = list(filter(lambda x: x > 10, numbers))
    doubled_numbers = list(map(lambda x: x * 2, filtered_numbers))

    print(f"Original List : {numbers}")
    print(f"Filtered Numbers : {filtered_numbers}")
    print(f"Doubled Numbers : {doubled_numbers}")
greater()