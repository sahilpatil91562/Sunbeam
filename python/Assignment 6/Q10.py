def discount():
    prices = [100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]
    discounted_prices = list(map(lambda x: x * 0.90, prices))

    print(f"Original Prices : {prices}")
    print(f"Discounted Prices : {discounted_prices}")
discount()