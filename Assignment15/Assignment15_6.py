# Write a lambda function using reduce() which accepts a list of numbers and returns maximum element

from functools import reduce

Minimum = lambda a, b: a if a < b else b

def main():
    no_of_elements = int(input("Enter how many elemnts you want : "))
    Data = []
    for i in range(1, no_of_elements + 1):
        no = int(input(f"Enter the {i} element : "))
        Data.append(no)

    RMin = reduce(Minimum,Data)
    print("Minimum of given numbers is : ",RMin)
    
if __name__ == "__main__":
    main()