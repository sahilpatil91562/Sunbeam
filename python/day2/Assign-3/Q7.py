def year(y1):
    y1=int(input("Enter year:"))

    if y1%4==0 and y1%100!=0 or y1%400==0:
        print(y1,"is a leap year")
    else:
        print(y1,"is not a leap year")
year(2020)