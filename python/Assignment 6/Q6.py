def sum():
    numbers1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    numbers2 = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    result = list(map(lambda x, y: x + y, numbers1, numbers2))

    print(f"First List : {numbers1}")
    print(f"Second List : {numbers2}")
    print(f"Sum of Lists : {result}")
sum()