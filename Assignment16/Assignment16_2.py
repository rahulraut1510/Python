# Write a program which contains one number named as ChkNum() which accept one parameter as number. If number is even then it 
# should display otherwise display Odd number on console.

def ChkNum(no):
    if no % 2 == 0 :
        return True

def main():
    num = int(input("Enter the number : "))
    result = ChkNum(num)
    if result == True:
        print("Even Number")
    else:
        print("Odd Number")

if __name__ == "__main__":
    main()