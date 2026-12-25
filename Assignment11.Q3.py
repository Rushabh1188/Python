def summation(num):
    digit=0
    sum=0

    while(num>0):
        digit=num % 10
        sum=sum+digit
        num=num // 10
    return sum  

def main():

    num=int(input("enter a number: "))
    result=0
    result=summation(num)
    print(result)

if __name__=="__main__":
    main()