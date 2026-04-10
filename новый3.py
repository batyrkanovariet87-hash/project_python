def calculate(a,b,operator="+"):
    if operator=="+":
        print(f"{a}+{b}={a+b}")
    elif operator=="-":
        print(f"{a}-{b}={a-b}")
    elif operator=="*":
        print(f"{a}*{b}={a*b}")
    elif operator=="/":
        if b!=0:
         print(f"{a}/{b}={a/b}")
        else:
            print("0 го болууго болбойт")
    else:
        print(f"{operator} мындай оператор жок")
calculate(5,8,"+")
calculate(15,5,"-")
calculate(5,8,"*")
calculate(15,3,"/")
a=int(input("биринчи санды жаз"))
b=int(input("экинчи санды жаз"))
operator=(input("операторду киргиз + - * /: "))

calculate(a,b,operator)


