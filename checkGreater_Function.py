def chkgreater(a,b):

    if a>b:
        print(a)
    else:
        print(b)
    return chkgreater
    

def main():
    result=chkgreater(a=10,b=20)
    print(result)

if __name__=="__main__":
    main()
