# Write a program which accepts one number from the user and returns the addition of its factors.

def FactorsAddition(no):
    Data = []
    for i in range(1,no):
        if no % i == 0:
            Data.append(i)
    add = 0
    for i in range(len(Data)) :
        add = add + Data[i]
    
    return add

def main():
    num = int(input("Enter the number : "))
    result = FactorsAddition(num)
    print(result)

if __name__ == "__main__":
   main()
