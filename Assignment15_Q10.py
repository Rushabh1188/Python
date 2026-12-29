CheckEven = lambda No : (No % 2 == 0)

def main():
    Data = []

    Size = int(input("Enter number of elements : "))

    

    for i in range(Size):
        No = int(input("Enter number : "))
        Data.append(No)

    print("Entered Data :",Data)

    FData = list(filter(CheckEven,Data))

    Count = len(FData)

    print("Even numbers are : ",FData)

    print("Count of even numbers is : ",Count)


if __name__ == "__main__":
    main()