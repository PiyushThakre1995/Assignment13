def Diamter(d):
    r=d/2

    return r

def circumcumference(C,pie):
    r=C/(2*pie)

    return r

def Areas(a,pie):
    r=(a/pie) **0.5

    return r
    

def main():
    Diameter=int(input("Enter the diameter Value:"))
    pie=3.14
    Circumference=int(input("Enter the Circumference value:"))
    Area=int(input("Enter the Area value:"))
    
    Ret=Diamter(Diameter)
    print("radius value is :", Ret)

    Ret=circumcumference(Circumference,pie)
    print("radius value is :", Ret)

    Ret=Areas(Area,pie)
    print("radius Area is :", Ret)



if __name__=="__main__":

    main()