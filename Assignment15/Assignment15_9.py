# Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements 

from functools import reduce

Product = lambda no1,no2 : no1 * no2 

def main():
    no_of_elements = int(input("Enter how many no of elements you want : "))
    Data = []

    for i in range(1, no_of_elements + 1):
        no = int(input(f"Enter the {i} element :"))
        Data.append(no)

    Rdata = reduce(Product,Data)

    print("Product of all elements: ", Rdata)

if __name__ == "__main__":
    main()