def factor(num):
    digit=0
    count=0

    while(num > 0):
        digit=num % 10
        count = count+1
        num = num // 10 

    return count

def main():
    num = int(input("Enter Number"))
    result=0
    result=factor(num)
    print(result)     


if __name__ == "__main__":
    main()