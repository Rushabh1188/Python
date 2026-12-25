def Bin(No):
    a = ""

    while No != 0:
        Num = No % 2
        a = str(Num) + a
        No= No // 2

    return a

def main():

    No =int(input("Enter the number: "))

    result = Bin(No)
    print(result)


if __name__=="__main__":
    main()