def dict():
    products={
        "TV":10,
        "Refrigerator":5,
        "Oven":13,
        "Mobile":7,
        "gyeser":0
                }
    print("0.Available products")
    print("1.Purchase the product")
    print("2.Out of stock")
    
    choice=int(input(("Enter choice:")))
    match choice:
        case 0:
            for i in products.items():
                    print(f"{i}")
        case 1:
            name=input("Enter the product to purchase:")
            if name in products:
                if products[name]>0:
                    products[name]=products[name]-1
                    print("Purchase Successful")
                    print(f"Remaining={products[name]}")
                else:
                    print("Out of stock")
            else:
                    print("Product not found")
        case 2:
              for name in products:
                   if products[name]==0:
                    print(name)

        case _:
            print("Inavlid choice")
    
dict()