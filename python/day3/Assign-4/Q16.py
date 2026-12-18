#Write a program to find common elements between two lists
def func1():
    list1=[1,2,3,4,5]
    list2=[4,5,6,7,8]
    common_elements=[]
    for i in list1:
        if i in list2:
            common_elements.append(i)
    print(f"common elements={common_elements}") 

func1()