def stud_info():
    stud = {
        "Name":"Sahil",
        "Age":"20",
        "Roll_no":"100850",
        "Marks":"95"
        }
    for key in stud:
     print(f"{key}={stud[key]}")
    stud['Marks']=90
    print(f"After updating marks={stud}")
    for key in stud:
         print(f"{key}={stud[key]}")
    stud['Grade']="A"
    for key in stud:
     print(f"After adding grade={stud}")
stud_info()