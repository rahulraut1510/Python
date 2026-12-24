# Write a program which accepts one number and prints all even number till that number.

def CheckEven(no):
    evenNumb = []
    for i in range(1,no+1):
        if (i % 2 == 0):
            evenNumb.append(i)
    return evenNumb


if __name__ == "__main__":
    value = int(input("Enter the number :"))
    ans = CheckEven(value)
    print("Even numbers are :",ans)

    
