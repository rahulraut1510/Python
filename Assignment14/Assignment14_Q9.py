#Write a lambda function which accepts two numbers and returns multiplication.

Multiplication = lambda no1,no2 : no1 * no2

def main():
    num1 = int(input("Enter the first number : "))
    num2 = int(input("Enter the second number : "))
    mul = Multiplication(num1,num2)
    print(f"Multiplication of 2 numbers {num1} and {num2} is ",mul)       

if __name__ == "__main__":
    main()
