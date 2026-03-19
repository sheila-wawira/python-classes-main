#Sheila Wawira 
#Admission no:BSCIT-05-0786/2023

from os import name


print("Hello world")
#pthon files:create/open, write, close
f = open("C:\\Users\\LENOVO\\Desktop\\python-classes-main\\sample.txt","w") #create and open file in write mode
print("This is sample text", file=f)
#write to file
a=20
b=40.3
sum=(a+b)
print("a=20",file=f)
print("b=40.3",file=f)
print("name ='Tuzinde'",file=f)
print("tall = True",file=f)
print("sum = (a+b)",file=f)
print("sum",sum, file=f) #60.3
print("The sum is", sum, file=f)        
print("Name is" + name + "and sum is", str(sum),file=f)
f.close()