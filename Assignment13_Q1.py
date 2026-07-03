def AreaOfRectangle(length,width):

    Area=length*width

    return Area

def main():
    a=int(input(("Enter the length:")))
    b=int(input(("Enter the width:")))

    Ret=AreaOfRectangle(a,b)

    print("Area of rectangle:", Ret)

if __name__=="__main__":
    main()