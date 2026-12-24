# Write a program which accepts one number and prints factorial of that number.

def factorial(no):
    total = no
    for i in range(1,no):
        total = total * i

    return total    

if __name__ == "__main__":
    num = int(input("Enter the number : "))
    ans = factorial(num)
    print("Factorial of number is : ",ans)
