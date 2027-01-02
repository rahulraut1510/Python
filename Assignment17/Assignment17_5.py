# Write a program which accepts one number from the user and checks whether the number is prime or not.

def isPrime(no):
    if no <= 1 :
        return False
    else:
        
        for i in range(2,int(no**0.5)+1):
            if no % i == 0:
                return False
                
        return True

def main():
    num = int(input("Enter the number : "))    
    result = isPrime(num)   
    if result == True:
        print("Prime number.")
    else:
        print("Not Prime number.")

if __name__ == "__main__":
    main()