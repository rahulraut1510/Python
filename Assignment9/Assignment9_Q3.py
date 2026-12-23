# Write a program which accepts one number and prints the square of that number

def Square(no):
    return no * no

if __name__ == "__main__":    
    ans = Square(int(input("Enter the number :")))
    print("Square of number is :",ans)