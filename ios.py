import math
a= float(input(" а ны киргис"))
b=float(input("b ны киргис "))
c=float(input("c ны киргис"))
d=b**2- 4*a*c
if d>0:
    x1=-b+math.sqrt(d)/2*a
    x2=-b-math.sqrt(d)/2*a
    print("x1=",x1
    "x2=",x2)
elif d==0:
    x=-b/2*a
    print()
elif d<0:
    #print("дискриминант не имеет корней")


