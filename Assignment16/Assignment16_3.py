# Write a program which contains one number named as Add() which accepts two numbers from user and return addition of that 2 number.

def Add(no1,no2):
    return no1 + no2

def main():
    num1 = int(input("Enter 1st number : "))
    num2 = int(input("Enter 2nd number : "))
    result = Add(num1,num2)
    print("Addition of 2 numbers are : ", result)

if __name__ == "__main__":
    main()