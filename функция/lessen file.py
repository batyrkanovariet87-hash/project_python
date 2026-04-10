def calculate(a,b,operator="+"):
    if operator=="+":
       print(f"{a}+{b}={a+b}")
    elif operator=="-":
        print(f"{a}-{b}={a-b}")
    elif operator=="*":
        print(f"{a}*{b}={a*b}")
    elif operator=="/":
        print(f"{a}/{b}={a/b}")
    else:
        print("мындай жок")
    calculate(5,8,"+")
    calculate(15,5,"-")
    calculate(5,8,"*")
    calculate(15,3,"/")





