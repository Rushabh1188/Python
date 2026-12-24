def square(num):
    square= num*num
    return square

def main():
    num=int(input("enter a number:"))
    result=square(num)
    print(result)

if __name__=="__main__":
   main()