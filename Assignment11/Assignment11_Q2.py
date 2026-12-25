#Write a program which accepts one number and prints count of digits in that number.

def countofDigits(listNo):
    cnt = 0
    for i in range(len(listNo)):
        cnt = cnt + 1
    return cnt
    
if __name__ == "__main__":
    numbers = list(input("Enter the numbers to be counted : "))
    numberCount = countofDigits(numbers)
    print("Count of entered no is : ", numberCount)
