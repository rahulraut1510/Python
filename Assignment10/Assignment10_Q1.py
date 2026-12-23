#Write a program which accepts one number and prints multiplication table of that number.

def Table(no):
    for i in range(1, 11):
        print(no, "*", i, "=", no * i)

if __name__ == "__main__":
    no = int(input("Enter a number: "))
    Table(no)