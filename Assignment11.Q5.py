def palindrome(num):
    rev=0
    while(num>0):
        digit=num % 10
        rev= rev * 10 + digit
        num = num //10 
    return rev

def main():
    num=int(input("enter a number: "))
    result=0
    
    result=palindrome(num)
    print(result)

if __name__=="__main__":
    main()