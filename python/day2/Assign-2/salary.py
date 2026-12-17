def calculate_salary():
    basic_salary=50000
    hra=basic_salary*0.2
    print(f"HRA={hra}")
    da=basic_salary*0.1
    print(f"da={da}")
    gross_salary=basic_salary+hra+da
    print(f"gross salary:",gross_salary)
    if gross_salary>50000:
        bonus=gross_salary*0.05
        print(f"bonus:",bonus)
    else:
        bonus=gross_salary*0.02
        print(f"bonus:",bonus)
 
    final_salary=gross_salary+bonus
    print(f"final salary:",final_salary)

calculate_salary()