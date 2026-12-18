def max():
    list=[10,20,30,40,50]
    max=list[0]
    for i in list:
        if i>max:
            max=i
    print(f"max of list={max}")
max()