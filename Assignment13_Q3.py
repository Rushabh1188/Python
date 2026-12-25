def Fac(a):
    Sum = 0
    for i in range(1,a):
        if (a % i==0):
            Sum=Sum+i
    return Sum
            

def main():
    a=int(input("Enter the No"))
    Result = 0
    Result = Fac(a)
    if (a==Result):
        print("It is a Prime Number")
    else:
        print("Its Not a Prime Number")

if __name__=="__main__":
    main()