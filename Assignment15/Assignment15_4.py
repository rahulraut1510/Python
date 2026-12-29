# Write a lambda function using reduce() which accepts a list of numbers and returns the addition of numbers
from functools import reduce

Addition = lambda no1,no2 : (no1 + no2)

def main():
    no_of_elements = int(input("Enter how many elemnts you want : "))
    Data = []
    for i in range(1, no_of_elements + 1):
        no = int(input(f"Enter the {i} element : "))
        Data.append(no)

    RAdd = reduce(Addition,Data)
    print("Addition of 2 numbers are : ",RAdd)
    
if __name__ == "__main__":
    main()