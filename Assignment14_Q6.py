CheckOdd = lambda A: (A % 2 != 0)

def main():
    No = int(input("Enter the number: "))
    A = CheckOdd(No)
    print("Number is odd : ", A)

if __name__ == "__main__":
    main()