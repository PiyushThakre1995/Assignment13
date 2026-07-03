def Resultcheck(a):

    if (a>=75):
        return "Distinction"
    elif(a>=60):
        return "First class"
    elif(a>=50):
        return "Second class"
    else:
        return "Fail"
    

def main():
    Marks=(int(input("Enter the Marks:")))
    Result=Resultcheck(Marks)

    print(Marks ,"grade:", Result)

if __name__=="__main__":
    main()