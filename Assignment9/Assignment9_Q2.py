# write a program which contains one function ChkGreater() than accepts 2 numbers and print greater one. 

def ChkGreater(no1,no2):
    if no1 > no2:
        return no1
    else :
        return no2

if __name__ == "__main__":
    num1 = int(input("Enter 1st number: "))
    num2 = int(input("Enter 2nd number: "))
    num = ChkGreater(num1, num2)

    print(num," is greater")
           