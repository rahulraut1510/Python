#Write a lambda function which accepts one number and returns square of that number
 
square = lambda no : no * no

def main():
    num = int(input("Enter the number : "))
    sqr = square(num)
    print("Square of entered no is : ", sqr)

if __name__ == "__main__":
    main()
    