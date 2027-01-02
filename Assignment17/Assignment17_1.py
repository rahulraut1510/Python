#Create one module named Arithmetic which contains 4 functions:

#Add() for addition
#Sub() for subtraction
#Mult() for multiplication
#Div() for division

#All functions accept two parameters as numbers and perform the operation.

#Write a Python program which calls all the functions from the Arithmetic module by accepting the parameters from the user.

import Arithmetic

def main():
    no1 = int(input("Enter the first number : "))
    no2 = int(input("Enter the second number : "))

    result = Arithmetic.Add(no1,no2)
    print("Addition of 2 numbers is : ",result)

    result = Arithmetic.Sub(no1,no2)
    print("Substraction of 2 numbers is : ",result)
    
    result = Arithmetic.Mult(no1,no2)
    print("Multiplication of 2 numbers is : ",result)
    
    result = Arithmetic.Div(no1,no2)
    print("Division of 2 numbers is : ",result)

if __name__ == "__main__":
    main()