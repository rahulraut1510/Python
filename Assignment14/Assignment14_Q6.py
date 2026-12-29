# Write a lambda function which accepts one number and returns true if its odd otherwise false

CheckOdd = lambda no : no % 2 != 0

def main():
    num = int(input("Enter the number : "))
    Result = CheckOdd(num)
    if Result == True:
        print("It is Odd number")
    else:
        print("Even number")    

if __name__ == "__main__":
    main()       