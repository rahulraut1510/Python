# Write a lambda function which accepts obe number and returns true if its even otherwise false

CheckEven = lambda no : no % 2 == 0

def main():
    num = int(input("Enter the number : "))
    Result = CheckEven(num)
    if Result == True:
        print("It is Even number")
    else:
        print("Odd number")    

if __name__ == "__main__":
    main()       