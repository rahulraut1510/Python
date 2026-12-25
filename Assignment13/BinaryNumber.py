# Write a program which one number and prints binary equivalent

def BinaryEquivalent(num):
    return bin(num).replace("0b", "")

def main():
    number = int(input("Enter a number: "))
    print(f"Binary equivalent of {number} is {BinaryEquivalent(number)}")

if __name__ == "__main__":
    main()