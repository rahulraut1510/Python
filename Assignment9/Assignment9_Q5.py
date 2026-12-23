#Write a program which accepts a number which is divisible by 3 and 5

def mod3n5(no):
    if (no % 3 == 0) and  (no % 5 == 0):
        return True

if __name__ == "__main__":
    value = int(input("Enter the number which is divisible by 3 and 5: "))
    ans = mod3n5(value)

    if ans == True:
        print("Number is divisible by 3 and 5")
    else:
        print("Number is either not divisible by 3 or 5 or both")        