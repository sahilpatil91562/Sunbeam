def exist():
    list=[1,2,3,4,5]
    num=int(input("enter number to check:"))
    if num in list:
        print(f"{num} is present in list")
    else:
        print(f"{num} is not present in list")
exist()