def sqr():
    numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15)
    even_numbers = ()

    for i in numbers:
     if i % 2 == 0:
        even_numbers += (i,)

    print(f"Original Tuple : {numbers}")
    print(f"Even Numbers : {even_numbers}")
sqr()