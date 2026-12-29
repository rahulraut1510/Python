# Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers

isOdd = lambda no : no % 2 != 0

def main():
    no_of_elements = int(input("Enter how many elemnts you want : "))
    Data = []
    for i in range(1, no_of_elements + 1):
        no = int(input(f"Enter the {i} element : "))
        Data.append(no)

    FOdd = list(filter(isOdd,Data))
    print("Odd numbers are : ",FOdd)
    
if __name__ == "__main__":
    main()