def Marks(a):

    if(a>= 75):
        print("Distinction")
    elif(a >= 60) and (a<= 75) :
        print("First Class")
    elif(a >= 50) and (a <= 60) :
        print("Second Class")
    else:
        print("Fail")
    

def Main():
    Mar = int(input("Enter your Marks :"))

    Marks(Mar)
if __name__=="__main__":
    Main()
