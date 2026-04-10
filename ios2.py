n=int(input("сан киргиз: "))
if n==0:
    print("0 жазылбайт")
else:
 numbers=[]
i=0
while  i < n:
    num=float(input("санды киргиз"))
    numbers.append(num)
    i+=1
s=0
for num in numbers:
    s+=num
average_manual=s/n

max_num=numbers[0]
min_num=numbers[0]

i=0
while i < n:
    if numbers[i] > max_num:
        max_num=numbers[i]
    if numbers[i]<min_num:
        min_num=numbers[i]
    i+=1
print("сумма",s)
print("орточо", average_manual)
print("эн чон",max_num)
print("эн кичине",min_num)
