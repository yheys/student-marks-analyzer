all=[
]
marks=[]
students=int(input("enter the number of student: "))
subjects=int(input("enter the number of subjects: "))
for student in range (students):
    marks = []
    for subject in range(subjects):
        mark=int(input(f"enter the mark of  student{student +1 } in subject {subject +1}:" ))
        marks.append(mark)
    print(marks)
    all.append(marks)
print(all)
highest=-1

for i,row in enumerate(all):
    for j, value in enumerate(row):
        print(f"student{i +1 } in subject {j +1} score : {value}")


    total=sum(row)
    print(f"total student {i +1}: {total}")
    avarage= total/subjects
    print(f"avarage of student {i+1}: {avarage} ")
    if avarage > highest:
        highest = avarage
        student_index = i
print(f" highest average is {highest} by student { student_index +1} .")

for j in range(subjects):  # loop through each subject (column)
    subject_total = 0
    for i in range(students):  # loop through each student (row)
        subject_total += all[i][j]
    subject_average = subject_total / students
    print(f"Subject {j + 1} average: {subject_average}")








