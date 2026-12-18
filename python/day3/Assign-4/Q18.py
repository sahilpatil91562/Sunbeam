def remove_duplicate():
    list=[1,2,3,2,4,1,3,2]
    new_list=[]
    for i in list:
        if i not in new_list:
            new_list.append(i)
    print(f"New list={new_list}")

remove_duplicate()