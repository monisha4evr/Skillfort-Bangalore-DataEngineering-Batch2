File handling 
----------------
    - to store data permanently , and we can access in the future 


2 types 
1. text file 
2. binary file  


mode 
r => read -> read the file
w => write  -> if file is not there then create new file , if file is already there then overwrite exsisting content    
a => append -> add new content to the end of exsising file
x => create new file 
w+ => write and read 
r+ => read and write 
a+ => append and read 
rb => read binary 
wb => write binary

syntax: var = open("file path",mode)

open the file 
do modification
closee the file 

to write content 2 methods 
write()
writelines()


file =open("sowmy.txt","w")
file.write("Wellcome to file handling\n Python is Intersting Language\n Easy to Learn\n simple syntax")
file.close()


file=open("Ganeswari.txt",'x')
file.close()

a=["apple\n","orange\n","banana\n","grapes"]
f=open("Ganeswari.txt",'w')
f.writelines(a)
f.close()

b=["Jasmine\n","rose\n","lotus\n","lily"]

m=open("Ganeswari.txt","a")
m.writelines(b)
m.close()


with 
- it automatically close 

# with open("filename","mode") as alias_name:

with open("dhana.txt","w") as f:
    f.write("Example")


to read 
1. read() -> it read whole content at the time
2. readline() -> it read one line at the time 
3. readlines() -> it read whole content and convert into list


seek() -> moves toward the specific position
tell() -> tells the current cursor position 

with open("Ganeswari.txt","r") as file:
    print(file.read() )

file=open("Ganeswari.txt","r")
print(file.read())
print(file.tell())
file.close()

with open("Ganeswari.txt","r") as file:
    print(file.readline() )
    print(file.tell())
    file.seek(52)
    print(file.readline() )
    print(file.tell())

with open("Ganeswari.txt","r") as file:
    print(file.readlines() )

file=open("Ganeswari.txt","r")
print(file.read(4))
file.close()








