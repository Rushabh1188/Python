def Area(Radius, PI = 3.14):
    Result = None
    Result= PI * Radius* Radius
    return Result

def main():

    Radius = int(input("Enter the Radius :"))
    result = Area(Radius)
    print("Area Of Circle :",result)
    
if __name__=="__main__":
    main()
