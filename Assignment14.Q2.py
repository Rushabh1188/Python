cube = lambda no: no**3

def main():
    num = int(input("enter a number:"))

    result=0
    result = cube(num)
    print(result)

if __name__=="__main__":
    main()