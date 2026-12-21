try:
    fname = input("Enter the file name/path : ")
    with open(fname, "r") as f:
        data = f.read()

    words = data.split()
    print(f"Total number of words in file : {len(words)}")
    
except FileNotFoundError as fe:
    print("Error :", fe)
    print("File not found.")
    
except Exception as e:
    print("Error :",e)