numbers = []
while True:
    num = int (input("сан киргис"))
    if num == 0:
        break
    numbers.append(num)
non_count=0
non2_sum=0
for n in numbers:
    if n<0:
        non_count+=1
    elif n>0:
        non2_sum+= n
print(f"тизмеси: {numbers}")
print(f"терс сандар: {non_count}")
print(f"он сандар:{non2_sum}")