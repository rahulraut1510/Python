#Write a lambda function which accepts two numbers and returns maximum number

MaximumNumber = lambda no1,no2 : no1 > no2

def main():
    num1 = int(input("Enter the first number : "))
    num2 = int(input("Enter the second number : "))
    max = MaximumNumber(num1,num2)
    if max == True:
        print(num1," is max number")
    else:
       print(num2," is max number")       

if __name__ == "__main__":
    main()
