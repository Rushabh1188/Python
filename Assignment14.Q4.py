minimum = lambda x,y : (x if x<y else y)

def main():
    no1= int(input("Enter first number: "))
    no2= int(input("Enter second number: "))
    result=minimum (no1,no2)
    print("Minimum number is:",result)
    

if __name__=="__main__":
    main()