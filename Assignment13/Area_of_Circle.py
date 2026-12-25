# Write a program which accepts radius of Circle and prints area of circle.

def AreaOfCircle(radius):
    return 3.14 * radius * radius

def main():
    radius = float(input("Enter the radius of the circle: "))
    print("Area of the circle:", AreaOfCircle(radius))

if __name__ == "__main__":
    main()