#Write a lambda function which accepts two numbers and returns addition.

Addition = lambda no1,no2 : no1 + no2

def main():
    num1 = int(input("Enter the first number : "))
    num2 = int(input("Enter the second number : "))
    sum = Addition(num1,num2)
    print(f"Addition of numbers {num1} and {num2} is ",sum)       

if __name__ == "__main__":
    main()
