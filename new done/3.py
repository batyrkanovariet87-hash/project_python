nums_list = []

for i in range(7):
    num = int(input(f"{i+1}-санды киргизиңиз: "))
    nums_list.append(num)

non_list = list(set(nums_list))

print(f" тизме: {nums_list}")
print(f"Кайталанбаган тизме: {non_list}")