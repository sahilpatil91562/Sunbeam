def min():
    list=[1,11,21,20,4]
    min=list[0]
    for i in list:
        if i<min:
            min=i   
    print(f"min of list={min}")
min()