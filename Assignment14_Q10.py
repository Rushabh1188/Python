Maximum = lambda A,B,C : (A if A > B and A > C else (B if B > C else C))

def main():

    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    No3 = int(input("Enter third number : "))

    A = Maximum(No1,No2,No3)

    print("Largest number is : ",A)


if __name__ == "__main__":
    main()