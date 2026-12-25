#Write a program which accepts 1 number and prints that many numbers in reverse order

def printReverse(num):
    rev = []
    for i in range(num,0,-1):
        rev.append(i)    
    print(rev)

def main():
    no = int(input("Enter the number : "))
    printReverse(no)

if (__name__ == "__main__"):
    main()