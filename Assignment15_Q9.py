from functools import reduce

Multiply = lambda A,B : (A * B)

def main():

    Size = int(input("Enter number of elements : "))

    Data = []

    for i in range(Size):
        No = int(input("Enter number : "))
        Data.append(No)

    print("Entered Data :",Data)

    RData = reduce(Multiply,Data)

    print("Product is : ",RData)


if __name__ == "__main__":
    main()