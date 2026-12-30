# Write a program which display 10 to 1 on screen.
def numbers():
    num = []
    for i in range(10,0,-1):
         num.append(i)
    return num


def main():
    result = numbers()

    print(result) 

if __name__ == "__main__":
    main()