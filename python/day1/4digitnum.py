num=int(input("Enter a 4 digit number:"))
print(f"Number={num}")
a=num//1000
b=(num%1000)//100
c=(num%100)//10
d=num%10
print(f"{a},{b},{c},{d}")


print(f"Reversed number={str(num)[::-1]}")