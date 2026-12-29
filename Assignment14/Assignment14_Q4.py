#Write a lambda function which accepts two numbers and returns maximum number

MinimumNumber = lambda no1,no2 : no1 < no2

def main():
    num1 = int(input("Enter the first number : "))
    num2 = int(input("Enter the second number : "))
    min = MinimumNumber(num1,num2)
    if min == True:
        print(num1," is minimum number")
    else:
       print(num2," is minimum number")       

if __name__ == "__main__":
    main()
