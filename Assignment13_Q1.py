def Areaofrectangle(a,b):
    Area = a * b
    return Area

def main():

    print("Area of Rectangle")
    a=int(input("Enter Length : "))
    b=int(input("Enter Breadth : "))

    result = Areaofrectangle(a,b)
    print("Area of Rectangle :", result)

if __name__=="__main__":
    main()
    