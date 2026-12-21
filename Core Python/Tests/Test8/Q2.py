class CustomError(Exception):
    pass

try:
    num = int(input("Enter a number: "))
    
    if num < 0:
        raise CustomError("You entered negative number.Negative numbers are not allowed.")
    print("You entered a number :", num)

except CustomError as e:
    print("CustomError:", e)

except ValueError as v:
    print("Error :",v)
    print("Please enter a valid integer.")