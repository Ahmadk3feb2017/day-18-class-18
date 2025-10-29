try:

# Take two numbers separated by a comma

    num1, num2 = eval(input("Enter two numbers, separated by a comma: "))

# Perform division

    result = num1 / num2

    print("Result is", result)

# Handling different types of errors

except ZeroDivisionError:

    print("Division by zero is an error!!")

except SyntaxError:

    print("Comma is missing. Enter numbers separated by a comma like this: 1, 2")

except:

    print("Wrong input")

else:

    print("No exceptions occurred")

finally:

    print("This will execute no matter what")