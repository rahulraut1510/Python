# Write a program which accepts a number ffrom user and prints that number of * on screen.

def printStars(noOfStars):    
    return "*"*noOfStars

def main():
    value = int(input("Enter the number : "))
    result = printStars(value)
    print(result)

if __name__ == "__main__":  
    main()