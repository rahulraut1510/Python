# Write a lambda function using filter() which accepts a list of strings and returns list of strings having lenght greater than 5
StringLength = lambda str : len(str) > 5

def main():
    no_of_strings = int(input("Enter how many strings you want to enter :"))
    strData  = []
    for i in range(1, no_of_strings + 1):
        str = input(f"Enter the {i} string : ")
        strData.append(str)

    Fstring = list(filter(StringLength, strData))

    print(Fstring)
    
if __name__ == "__main__":
    main()

