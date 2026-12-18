#Write a program to create a new list containing only numbers greater than 10.
def func1():
    list=[5,15,8,35,45]
    new_list=[]
    for i in list:
        if i>10:
            new_list.append(i)
    print(f"new list={new_list}")
func1()