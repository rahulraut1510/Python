# Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers

isEven = lambda no : no % 2 == 0

def main():
    no_of_elements = int(input("Enter how many elemnts you want : "))
    Data = []
    for i in range(no_of_elements):
        no = int(input(f"Enter the {i} element : "))
        Data.append(no)

    FEven = list(filter(isEven,Data))
    print("Even numbers are : ",FEven)
    
if __name__ == "__main__":
    main()