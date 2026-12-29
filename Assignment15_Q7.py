CheckLength = lambda A : (len(A) > 5)

def main():

    Size = int(input("Enter number of strings : "))

    Data = []

    for i in range(Size):
        A = input("Enter string : ")
        Data.append(A)

    print("Input Data :",Data)

    FData = list(filter(CheckLength,Data))

    print("Strings having length greater than 5 : ",FData)


if __name__ == "__main__":
    main()