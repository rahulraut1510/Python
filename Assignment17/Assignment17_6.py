# Write a program which accepts one number and displays the below pattern.

#*   *   *   *   *
#*   *   *   *
#*   *   *
#*   *
#*

def PatternDisplay(no):
    for i in range(no,0,-1):
        print("*   "*i)

def main():
    value = int(input("Enter the number : "))
    PatternDisplay(value)

if __name__ == "__main__":
    main()