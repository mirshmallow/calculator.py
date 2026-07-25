# Python Simple Calculator

num1 = float(input("Enter the 1st number: "))
while True:
    operator = input("Enter an operator (+ - * /): ")
    num2 = float(input("Enter the 2nd number: "))

    # Calculating according to the operator
    if operator == "+":
        result = num1 + num2
        print(f"The result is {round(result, 3)}")
    elif operator == "-":
        result = num1 - num2
        print(f"The result is {round(result, 3)}")
    elif operator == "*":
        result = num1 * num2
        print(f"The result is {round(result, 3)}")
    elif operator == "/":
        result = num1 / num2
        print(f"The result is {round(result, 3)}")
    else:
        print(f"'{operator}' is not a valid operator")

    # Asking if user wants to continue
    cal_continue = input("Do you want to continue (Y/N): ").lower()

    # Checking if user has pressed y or n
    while cal_continue not in ("y", "n"):
       print("You should press Y or N")
       cal_continue = input("Do you want to continue (Y/N): ").lower()
    if cal_continue == "y":
        num1 = result
    elif cal_continue == "n":
        # Confirming exit
        confirm_exit = input("Are you sure you want to exit? (Y/N): ").lower()
        while confirm_exit not in ("y", "n"):
            print("You should press Y or N")
            confirm_exit = input("Are you sure you want to exit? (Y/N): ").lower()
        if confirm_exit == "y":
            break
        else:
            num1 = result