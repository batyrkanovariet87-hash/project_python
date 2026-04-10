import math
a=float(input("сан киргис"))
else:
numbers=[]
i=0
for i in range(a):
    num=float(input("{i+1}, санды киргис "))
    lok.append(num)
b=0
for num in lok:
    b+=num
c=b/a
max_num=a[0]
min_num=a[0]
i=[0]
while i < a:
    if numbers[i]>max_num:
        max_num=a[i]
    if numbers[i]<min_num:
        min_num=a[i]
    i+=1
print("сумма")