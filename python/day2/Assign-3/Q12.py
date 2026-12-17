def fact(num):
    fact=1
    i=1
    while i<=num:
        fact=fact*i
        i=i+1
    print("Factorial of",num,"is:",fact)
fact(5)