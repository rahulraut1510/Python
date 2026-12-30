# Write a program which accepts a input from user and checks whether that number is positive or negative or zero.

def NumberCheck(no):
    check = ""
    if no > 0 :
        check = "Positive Number"
        return  check
    elif no < 0 :
        check = "Negative Number"
        return  check
    else:
        check = "Zero"
        return  check

def main():
    cno = int(input("Enter number :"))
    result = NumberCheck(cno)
    print(result)

if __name__ == "__main__":
    main()
