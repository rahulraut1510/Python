# Write a program which accepts length and width of rectangle and prints area.

def AreaOfRectangle(length, width):
    return length * width

def main():
    l = int(input("Enter Length of rectangle : "))
    w = int(input("Enter width of rectangle : "))

    Area = AreaOfRectangle(length=l,width=w)
    print("Area of rectangle is ", Area)

if __name__ == "__main__":
    main()

