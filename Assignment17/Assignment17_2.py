#Write a program which accepts one number and displays the below pattern.
#input = 5

#Output
#*   *   *   *   *
#*   *   *   *   *
#*   *   *   *   *
#*   *   *   *   *
#*   *   *   *   *

def PatternPrint(no):
    pattern = []
    for i in  range(no):
        pattern.append("*")

    return pattern
        

def main():
    num = int(input("Enter the number : "))
    result = PatternPrint(num)
    for j in range(num):
        #print(result)
        print(" ".join(result))

if __name__ =="__main__":
    main()