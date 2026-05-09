try:
    a=int(input("Enter a number: "))
    b=int(input("Enter another number: "))

    print("what kind of operation do you want to perform?.\n press + for addition\n press - for subtraction\n press * for multiplication\n press / for division")
    o=input("Enter operation: ")
    match o:
        case "+":
            print(f"The sum of {a} and {b} is {a+b}")
        case "-":
            print(f"The difference of {a} and {b} is {a-b}")
        case "*":
            print(f"The product of {a} and {b} is {a*b}")
        case "/":
            if b != 0:
                print(f"The division of {a} by {b} gives {a/b}")
            else:
                print("Error: Division by zero is not allowed.")
        case _:
            print("Invalid operation selected.")


except Exception as e:
    print("Invalid input. Please enter numeric values.")
    exit()