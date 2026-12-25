def even():
      even_numbers = set() 
      for i in range(1, 21):
       if i % 2 == 0:
          even_numbers.add(i)
       
      print(f"Even Numbers : {even_numbers}")
even()