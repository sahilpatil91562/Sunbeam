def count(num):
    count=0
    while num>0:
        num=num//10
        count=count+1
    print("Number of digits are:",count)
count(12345)
count(9370422451)