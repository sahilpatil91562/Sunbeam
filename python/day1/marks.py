m1 = int(input("Enter marks of first subject: "))
m2 = int(input("Enter marks of second subject: "))
m3 = int(input("Enter marks of third subject: "))

avg = (m1 + m2 + m3) / 3

print("Average =", avg)

if avg >= 90:
    print("Grade A")

elif avg >= 80:
    print("Grade B")

elif avg >= 70:
    print("Grade C")

elif avg >= 60:
    print("Grade D")

else:
    print("Grade F")