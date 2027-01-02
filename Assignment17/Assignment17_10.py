# Write a program which accept number from user and return addition of digits in that number

def AdditionOfDigits(no):
    sum = 0
    while no > 0:
        digit = no % 10
        sum = sum + digit
        no = no // 10
    return sum

def main():
    num = int(input("Enter the numbers : "))
    result = AdditionOfDigits(num)
    print("Addition of digits is :", result)

if __name__ == "__main__":
    main()
