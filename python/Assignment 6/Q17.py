def filt():
    numbers = [1, 2, 5, 10, 12, 15, 20, 23, 25, 30]
    result = list(filter(lambda x: x % 5 == 0, numbers))

    print(f"Original List : {numbers}")
    print(f"Multiples of 5 : {result}")
filt()