#Write a program which accepts one number and checks whether it is prime or not.

def primeNumber(no):
    count = 0
    for i in range(2,(no//2)):
        if (no % i == 0):
            count = count + 1 
    return count

def main():
    primeNo = int(input("Enter the Positive no: "))
    if(primeNo > 1):
        isPrime = primeNumber(primeNo)
        if (isPrime >=1):
            print(primeNo ," is not Prime Number.")
        else:
            print(primeNo ," is Prime Number.")    
    else:
        print("Enter the Number Greater than 1")

if __name__ == "__main__":
    main()
