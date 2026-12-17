def palindrome(num):
    temp=num
    rev=0
    while num>0:
        digit=num%10
        rev=rev*10+digit
        num=num//10
    if temp==rev:
        print(temp,"is a palindrome")
    else:
        print(temp,"is not a palindrome")
palindrome(121)
palindrome(123)