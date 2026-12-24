# Write a program which accepts one number and prints all odd numbers till that number

def OddNumber(no):
    oddnums = list()
    for i in range(1,no+1):
        if(i % 2 != 0):
            oddnums.append(i)
    return oddnums


if __name__ == "__main__":
    value = int(input("Enter the number :"))
    ans = OddNumber(value)
    print("Odd numbers are : ",ans)            
