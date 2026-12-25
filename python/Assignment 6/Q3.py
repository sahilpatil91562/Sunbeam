def sqr():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    result = list(map(lambda x: x * 10, numbers))
    print(f"Original List : {numbers}")
    print(f"Multiplied List : {result}")
sqr()
