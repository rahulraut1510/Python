# Write a program which accepts one number and prints its factor.

def factor(no):
    numbs = list()
    for i in range(1,no+1):
        if no % i == 0:
            numbs.append(i)
    return numbs

def main():
    value = int(input("Enter the number : "))
    fact = factor(value)
    print("Factors of numbers are : ",fact)

if (__name__ == "__main__"):
    main()
