def addition(no1,no2):
    result=0
    result=no1+no2
    return result

def substraction(no1,no2):
    result=0
    result=no1-no2
    return result

def division(no1,no2):
    result=0
    result=no1/no2
    return result

def multiplication(no1,no2):
    result=0
    result=no1*no2
    return result

def main():
    no1=int(input("Enter no1:"))
    no2=int(input("Enter no2:"))

    result=0
    result=addition(no1,no2)
    print("Addition of two numbers:", result)

    result=substraction(no1,no2)
    print("Subtraction of two numbers:", result)

    result=division(no1,no2)
    print("Division of two numbers:", result)

    result=multiplication(no1,no2)
    print("Multiplication of two numbers:", result)


if __name__=="__main__":
    main()