# Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each numbers

Square = lambda no : no*no

def main():
    no_of_elements = int(input("Enter how many number of elements you want : "))
    Data = []
    for i in range(1, no_of_elements + 1 ):
        no = int(input(f"Enter the {i} element : "))
        Data.append(no)

    MData = list(map(Square,Data))
    print("Squares of numbers are : ",MData)

if __name__ == "__main__":
    main()