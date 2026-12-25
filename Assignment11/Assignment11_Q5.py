#Write a program which accepts one number and check whether it is palindrome or not.


def palindrome(nos):
    listNos = ""
    for i in range(len(nos) - 1, -1,-1):        
        listNos = listNos + nos[i]
    
    if (nos == listNos):
        return True

def main():
    numList = input("Enter the no: ")
    isPalindrome = palindrome(numList)
    if (isPalindrome == True):
        print("Number is Palindrome ")
    else:
        print("Number is not Palindrome")    

if __name__ == "__main__":
    main()
