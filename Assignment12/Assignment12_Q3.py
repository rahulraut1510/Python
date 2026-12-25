# Write program which accepts two numbers and perform addition, subtraction, multiplication and division.

def add(num1,num2):
    return num1 + num2

def subtract(num1,num2):
    return num1 - num2

def multiply(num1,num2):
    return num1 * num2

def divide(num1,num2):
    if num2 == 0:
        return "Error: Division by zero is not allowed."
    return num1 / num2

def main():
    number1 = float(input("Enter the first number: "))
    number2 = float(input("Enter the second number: "))

    print("Addition:", add(number1, number2))
    print("Subtraction:", subtract(number1, number2))
    print("Multiplication:", multiply(number1, number2))
    print("Division:", divide(number1, number2))

if __name__ == "__main__":  
    main()