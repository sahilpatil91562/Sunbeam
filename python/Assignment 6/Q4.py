def temp():
    temperatures = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    fahrenheit = list(map(lambda c: (c * 9/5) + 32, temperatures))
    print(f"Celsius : {temperatures}")
    print(f"Fahrenheit : {fahrenheit}")
temp()