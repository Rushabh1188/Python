def factor(no):
    for i in range(1,no+1):
        if no %i==0:
            print(i)



def main():
    result=int(input("Enter a number:"))
    factor(no=result)


if __name__ == "__main__":
    main()