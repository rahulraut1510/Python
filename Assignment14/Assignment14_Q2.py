#Write a lambda function which accepts one number and returns cube of that number

Cube = lambda no : no ** 3

def main():
    num = int(input("Enter the number : "))
    cube = Cube(num)
    print("Cube of entered no is : ", cube)    

if __name__ == "__main__":
    main()
