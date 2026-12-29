CheckDivisible = lambda No : (No % 3 == 0 and No % 5 == 0)

def main():

    Data = []
    Size = int(input("Enter number of elements : "))

    for i in range(Size):
        No = int(input("Enter number : "))
        Data.append(No)

    print("Entered Data :",Data)

    FData = list(filter(CheckDivisible,Data))

    print("Numbers divisible by 3 and 5 : ",FData)


if __name__ == "__main__":
    main()