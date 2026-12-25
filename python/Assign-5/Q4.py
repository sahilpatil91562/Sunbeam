def day():
    monday={"sahil","ram","suresh","ganesh","sita"}
    tuesday={"sita","meena","rahul","ram","raju"}
    print(f"Students attended both the days:{monday.intersection(tuesday)}")
    print(f"Students attended only monday:{monday.difference(tuesday)}")
    print(f"Students attended only monday:{tuesday.difference(monday)}")
        
day()