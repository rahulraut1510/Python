# Write a program which accepts one number from the user and returns its factorial.

def Factorial(no):
    result = 1
    for i in range(no,1,-1):
        result = result * i

    return result

def main():
    num = int(input("Enter the number : "))
    Ans = Factorial(num)
    print("Factorial of number is : ",Ans)

if __name__ == "__main__":
    main()