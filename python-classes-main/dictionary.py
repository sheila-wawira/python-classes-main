#Sheila Wawira   
#Admission no:BSCIT-05-0786/2023
#dictionary
f=open("C:\\Users\\LENOVO\\Desktop\\python-classes-main\\dictionary.txt","w")
person ={
    "name": "Sheila Wawira",
    "age":20,
    "Reg_NO":"bscit-05-0786/2023",
    "bank balance":25000000,
    "DoB": "21st October 2004"
    }
student =person.copy()
student = person.get("bank balance")
student =person.items()
print(student,file=f)
print(person,file=f)
f.close()