square = lambda no: no ** 2

def main():

    num = int(input("Enter a number:"))
    result=0
    result = square(num)
    print("Square of x is:",result)

if __name__ == "__main__":
    main()