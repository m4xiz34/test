student_dict = {"Rebel":42, "Jard" :78, "Rose":91, "Bobo":31, "Galf": 80}
print(student_dict)
sum = 0
for x in student_dict.values():
    sum = sum + x
avg = sum/len(student_dict)
print(avg)

maxi=max(student_dict.values())
print("Maximum score:", maxi)

mini=min(student_dict.values())
print("Minimun score:", mini)

stud = input("Student's name you want to look for!: ")

result = student_dict.get(stud)
print(result)
