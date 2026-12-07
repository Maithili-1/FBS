list = input("Enter strings separated by space : ").split()

newList = [s.upper() for s in list]

print("Original List:", list)
print("Uppercase List:", newList)