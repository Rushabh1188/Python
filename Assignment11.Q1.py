def prime(num):
    count =0
    for i in range(1,num+1):
        if (num%i==0):
            count=count+1

    return count


def main():

    num=int(input("Enter an Number: "))
    result =0
    result=prime(num)
    if(result == 2):
        print("this is prime Number ")
    else:
        print("this is not prime Number ")

            

if __name__=="__main__":
    main()