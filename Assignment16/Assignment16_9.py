# Write a program which display 1st 10 even numbers on screen.

def displayEvenNumbers():
    EvenNos = []
    for i in range(2,22,2):
        EvenNos.append(i)

    return EvenNos

def main():
    result = displayEvenNumbers()
    print(result)

if __name__ == "__main__":
    main() 