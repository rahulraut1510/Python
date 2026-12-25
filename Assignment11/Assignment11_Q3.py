#Write a program which accepts one number and prints sum of digits.

def countofDigits(listNo):
    sum = 0
    for i in range(len(listNo)):
        sum = sum + int(listNo[i])
    return sum

def main():
    numbers = list(input("Enter the numbers to be counted : "))
    numberCount = countofDigits(numbers)
    print("Count of entered no is : ", numberCount)

if __name__ == "__main__":
   main()
