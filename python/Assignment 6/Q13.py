def list():
    numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
    result = list(filter(lambda x: x > 50, numbers))

    print(f"Original List : {numbers}")
    print(f"Numbers Greater Than 50 : {result}")
list()