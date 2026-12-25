def marks():
    student={
        "Sahil":80,
        "Arya":95,
        "Satyam":89,
        "Ritesh":90,
        "Vedant":92
    }
    print("1.Students:")
    print("2.Add student")
    print("3.search student")
    print("4.update marks")
    print("5.display topper")
    choice=int(input("Enter choice:"))
    match choice:
        case 1 :
                name=("Enter the student Name:")
                marks=("Enter the student marks:")
                student[name]=marks
                print("Student added succesfully")
        case 2:
              name=("Enter the student Name:")
              if name in student:
                    print(f"Marks={student[name]}")
              else:
                    print("Student not found")
        case 3:
                name=("Enter the student Name:")
                if name in student:
                      marks=int(input("Enter new marks"))
                      student[name]=marks
                      print("marks updated")
                else:
                      print("Student not found")
        case 4:
                 name=("Enter the student Name:")
                 if name in student:
                       del student[name]
                       print("student deleted")
                 else:
                       print("student not found")
        case 5:
                topper=max(student,key=student.get)
                print(f"Topper={topper}")
                print(f"Marks={student[topper]}")  
        case _:
                print("Invalid choice")
    print(f"All students={student}")         

              
marks()