# Write a program which accaepts one character and checks whether it is vowel or consonant.

def checkVowel(ch):
    if((ch == "a" or ch == "A") or (ch =="e" or ch == "E") or (ch == "i" or ch == "I") 
       or (ch == "o" or ch == "O") or (ch == "u" or ch == "U")):
        return True
    
def main():
    char = input("Enter the character : ")
    if (checkVowel(char) == True):
        print("Vowel")
    else:
        print("Consonant")    

if __name__ == "__main__":
    main()
