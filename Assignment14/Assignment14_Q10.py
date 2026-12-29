#Write a lambda function which accepts 3 numbers and returns largest of it.

#Largest = lambda no1,no2,no3 : max(no1,no2,no3)

Largest = lambda no1,no2,no3: (no1 if no1 >= no2 and no1 >= no3 else no2 if no2>=no3 else no3)

def main():
    num1 = int(input("Enter the first number : "))
    num2 = int(input("Enter the second number : "))
    num3 = int(input("Enter the third number : "))
    no = Largest(num1,num2, num3)
    print("Largest of 3 numbers is ",no)       

if __name__ == "__main__":
    main()
