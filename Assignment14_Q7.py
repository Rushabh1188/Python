Divide = lambda A: (A % 5 == 0)

def main():
    No = int(input("Enter the number: "))
    A = Divide(No)
    print("Divisible by 5 :", A)

if __name__ == "__main__":
    main()