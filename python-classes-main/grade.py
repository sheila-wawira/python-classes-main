#Sheila Wawira   
#Admission no:BSCIT-05-0786/2023
#grade
f=open("C:\\Users\\LENOVO\\Desktop\\grade.txt","w")
subject1 =int(input("Enter marks for subject1:"))
subject2 =int(input("Enter marks for subject2:"))
subject3 =int(input("Enter marks for subject3:"))
average =(subject1 + subject2 + subject3)/3
if (average >= 70 and average <= 100):
    grade = "A"
elif(average >=60 and average <70):
    grade = "B"
elif(average >=50 and average <60):
    grade = "C"
elif(average >=40 and average <50):
    grade = "D" 
else:
    grade = "F"
print("your grade is:",grade,file=f)
f.close()