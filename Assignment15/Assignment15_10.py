# Write a lambda function using reduce() which accepts a list of numbers and returns the count of even numbers. 

EvenCount = lambda no : no % 2 == 0 

def main():
    no_of_elements = int(input("Enter how many no of elements you want : "))
    Data = []

    for i in range(1, no_of_elements + 1):
        no = int(input(f"Enter the {i} element :"))
        Data.append(no)

    Fdata = list(filter(EvenCount,Data))
 
    print("Count of Even numbers are :", len(Fdata))

if __name__ == "__main__":
    main()