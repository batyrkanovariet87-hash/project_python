students = []
for i  in range(1):
    name=input(f"{i+1} name  student:")
    years=input(f"{i+1} years student:")
    grade=int(input(f"{i+1} grade in student:"))

    student ={
        "name":name,
        "years":years,
        "grade":grade
    }
    students.append(student)
for student in students:
    if student["grade"] >80:
       print(student)

