# substraction function
def sub_numbers(num1, num2):
    return num1 - num2
def multiply_numbers(num1, num2):
    return num1 * num2
def divide_numbers(num1, num2):
    if num2 != 0:
        return num1 / num2
    else:
        return "Error: Division by zero is not allowed."
def add_numbers(num1, num2):
    return num1 + num2
num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))    
choice = input("Enter the operation (+, -, *, /): ")
if choice == '+':
    result = add_numbers(num1, num2)
    print(f"The result of addition is: {result}")           
if choice == '-':
    result = sub_numbers(num1, num2)
    print(f"The result of subtraction is: {result}")
if choice == '*':
    result = multiply_numbers(num1, num2)
    print(f"The result of multiplication is: {result}")
if choice == '/':
    result = divide_numbers(num1, num2)
    print(f"The result of division is: {result}")