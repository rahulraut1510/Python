# Write a program which accepts one number and displays the below pattern.

# 1   
# 1   2   
# 1   2   3   
# 1   2   3   4   
# 1   2   3   4   5


def NumberPattern(no):
    for i in range(1, no + 1):         
        for j in range(1, i + 1):
            print(j, end="  ")
        print()   

def main():
    num = int(input("Enter the number : "))
    NumberPattern(num)
    
if __name__ == "__main__":
    main()

