print(" ================================ \n SMART CALCULATOR \n ================================ \n Welcome! Let's calculate.")

first_number = float(input("Enter the first number : "))
second_number = float(input("Enter the second number : "))

operation = int(input("Choose your operation \n 1 - Addition(+) \n 2 - Subtraction(-) \n 3 - Division(/) \n 4 - Multiplication(*) \n : "))

calculation_done = False

if operation == 1:
    result = first_number + second_number
    calculation_done = True
elif operation == 2:
    result = first_number - second_number
    calculation_done = True
elif operation == 3:
    if second_number == 0:
        print("Cannot divide with 0")
    else:
        result = first_number / second_number
        calculation_done = True
elif operation == 4:
    result = first_number * second_number
    calculation_done = True
else:
    print("Invalid Operation selected")

if calculation_done:
    print("================================")
    print("CALCULATION RESULT")
    print("================================")
    print("Your result comes out to be:", result)
    print("Thanks for using smart calculator!")
