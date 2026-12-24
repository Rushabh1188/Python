def cube(num):
    cube= num*num*num
    return cube


def main():
    num=int(input("Enter a number: "))
    result=cube(num)
    print(result)

if __name__=="__main__":
    main()