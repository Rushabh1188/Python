number = lambda no : (no%2 == 0)

if number (no):
    print("it is even no")
else:
    print("It is odd no")

def main():
    no=int(input("enter a number:"))
    result = 0
    result=number(no)
    print(result)


if __name__=="__main__":
    main()