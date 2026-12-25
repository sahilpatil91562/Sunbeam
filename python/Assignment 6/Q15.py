def pos():
    numbers = [-10, -5, 0, 5, 10, 15, -20, 25, 30, -15]
    positive_numbers = list(filter(lambda x: x > 0, numbers))

    print(f"Original List : {numbers}")
    print(f"Positive Numbers : {positive_numbers}")
pos()