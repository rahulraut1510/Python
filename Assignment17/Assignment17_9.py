#Write a program which accept number from user and return number of digits in that number.

#Input: 5187934
#Output: 7

def NoofDigits(no):
    count = 0
    while no > 0:
        count = count + 1
        no = no // 10
    return count

def main():
    num = int(input("Enter the numbers : "))
    result = NoofDigits(num)
    print("Number of digits:", result)

if __name__ == "__main__":
    main()
