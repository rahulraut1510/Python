# write a program which accepts name from user and display lenght of its name.

def displayLength(name):
    return len(name)

def main():
    strName = input("Enter Name : ")
    result = displayLength(strName)
    print("The length of entered name is : ",result)

if __name__ == "__main__":
    main()