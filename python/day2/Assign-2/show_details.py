def show_details(name,age,city):
    print("Name:",name)
    print("Age:",age)
    print("City:",city.upper())
    if(age<18):
        print(name,"is minor")
    elif(age>=18 and age<60):
        print(name,"is adult")
    else:
        print(name,"is senior citizen")
show_details("sahil",20,"sangli")
show_details("Aryan",21,"pune")
show_details("Aryaa",60,"unknown")