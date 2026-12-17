def marks(mark):
    mark=int(input("Enter marks:"))
    if mark>=90:
        print("Grade A")    
    elif mark>=75:
        print("Grade B")
    elif mark>=50:
        print("Grade C")
    else:
        print("Fail")

marks(86)
marks(72)
marks(45)