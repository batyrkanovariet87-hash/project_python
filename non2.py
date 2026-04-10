grades={"math":5, "english":4, "python":5}
nums=input("сабактын атын жаз:")
if nums in grades:
    print(f"{nums}:{grades[nums]}")
else:
    print("бул сабак табылган жок")
