# Write a lambda function which accepts one number and returns true if its divisible by 5

Divisible = lambda no : no % 5 == 0

def main():
    num = int(input("Enter the number : "))
    Result = Divisible(num)
    if Result == True:
        print("Divisible by 5")
    else:
        print("Not Divisible")    

if __name__ == "__main__":
    main()       