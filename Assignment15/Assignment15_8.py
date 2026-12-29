# Write a lambda function using filter() which accepts a lists of numbers and returns a list of numbers divible by both 3 and 5.

Divisible = lambda num : num % 3 == 0 and num % 5 == 0

def main():
    no_of_elements = int(input("Enter how many no of elements you want : "))
    Data = []
    for i in range(1, no_of_elements + 1):
        no = int(input(f"Enter the {i} element :"))
        Data.append(no)
    Fdata = list(filter(Divisible,Data))
    print(Fdata)
    

if __name__ == "__main__":
    main()