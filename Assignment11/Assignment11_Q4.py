#Write a program which accepts one number and print of that number


def reverseNumber(nos):
    listNos = ""
    for i in range(len(nos) - 1, -1,-1):
        listNos = listNos + nos[i]
    return listNos

def main():
    numList = list(input("Enter th no: "))
    reversed = reverseNumber(numList)
    print("Reversed nos are : ",reversed)

if __name__ == "__main__":
    main()