#Write a program which accepts 1 number and prints that many numbers starting from 1.

def printNumbers(n):
    num = []
    for i in range(1, n + 1):
        num.append(i)
        
    print(num)    

def main():
    number = int(input("Enter the number : "))
    printNumbers(number)    

if (__name__ == "__main__"):
    main()                