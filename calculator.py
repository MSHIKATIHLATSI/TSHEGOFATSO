def calculator():
    while True
    try:
        num1=fl0at(input("Enter the first number:" ))
        operator=input("Enter the operator(+,-,*,/):")
        num2=float(input("Enter the second number:"))
        if operator == "+":
            print(f"{num1}) + {num2} = {num1 + num2}")
        elif operator == "-":
            print(f"{num1}) - {num2} = {num1 - num2}")
        elif operator == "*":
            print(f"{num1}) * {num2} = {num1 * num2}")
        elif operator ==  " \ ":
            print(f"{num1} / {num2} = {num1 / num2}")
            if num2 != 0:
                print(f"{num1} / {num2 =} {num1 / num2}")
            else:
                print("Error : division by zero is not allowed")
        else :
            print("Error : invalid operator")
    except ValueError :
print( "Error: Invalid input. Please enter a number.") 
cont = input("Do you want to continue? (y/n):") 
if cont.lower() != "y":
break     