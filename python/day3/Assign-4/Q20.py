def second_large():
    list=[10,20,5,12,90]
    print(f"list={list}")
    list.sort(reverse=True)
    print(f"list={list}")
    print(f"second largest no is={list.index(20)}")
second_large()
