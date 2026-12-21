li = [11,54,38,20,67,43,89]

try:
    ind = int(input("Enter an index : "))
    print(f"Element at index {ind} := {li[ind]}")

except IndexError as i:
    print("Error :",i)    
except ValueError as v:
    print("Error :",v)
    print("Please enter a valid integer.")