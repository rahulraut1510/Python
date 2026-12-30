# Write a program which contains one function that accepts one number from user and returns true if number is divisible by 5 other wise false.


def ChkNum(no):
    if no % 5 == 0 :
        return True
    else:
        return False

def main():
    num = int(input("Enter the number : "))
    result = ChkNum(num)
    print(result)

if __name__ == "__main__":
    main()