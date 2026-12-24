# Write a program which accepts one number and prints sum of first N natural numbers.

def SumOfNaturalNumbers(n):
    sum = 0
    for i in range(1, n + 1):
        sum += i
    return sum  

if __name__ == "__main__":
    no = int(input("Enter the number : "))
    SumOfNumbers = SumOfNaturalNumbers(no)
    print("Sum of Natural number is :",SumOfNumbers) 