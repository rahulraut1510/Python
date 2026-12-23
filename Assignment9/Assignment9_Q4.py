# Write a program which accepts one number and prints the cube of that number

def Cube(no):
    return no * no * no

if __name__ == "__main__":    
    ans = Cube(int(input("Enter the number :")))
    print("Cube of number is :",ans)