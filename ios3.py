import math
a=float(input("а ны киргиз " ))
b=float(input("b ны киргиз " ))
c=float(input("c ны киргиз " ))
D=b**2-4*a*c
print("дискриминант равен:")
print("D=b**2-4*a*c=",b,"**",2,"-",4,"*",a,"c","=",D)
if D>0:
    print("D>0 уравнение имеет корней которые находятся по формулам")

    x1=-b-math.sqrt(D)/2*a
    x2=-b+math.sqrt(D)/2*a
    print("x1=",x1,
   " x2=", x2)
    print(" x1=-b-math.sqrt(D)/2*a=","-",math.sqrt(D),"/",2,"*",a,x1)
    print(" x2=-b+math.sqrt(D)/2*a=","+",math.sqrt(D),"/",2,"*",a,x2)
elif D<0:
    print("D<0  уравнение не имеет корней")

elif D==0:
    print("D=0 уравнение имеет один корень который находятся по формуле")
    x=-b/2*a
    print("x=-b/2*a=","-",b,"/",2,"*",a,"=",x)
    print()
else:
    print("нет решения")

