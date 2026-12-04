python 
- high level programming Language 
- interpreter  (partially interpreted) -pvm (Python Pirtual Machine)  compile -> bytecode -> pvm (line by line read)
- General purpose programming language 
- cross platform support


features:
- simple and readable syntax 
- cross platform 
- multiple Paradigms (top down (functional) and botton up (oops) )

rules:
1. case sensitive  
2. Identation is important 
3. no need for { } 
4. statement automatically ends in a new line 
5. to save : .py 


print('hello World')

variable : 
    container 

a=10
print("A value",a) 
print(id(a))
b=10
print(b)
print(id(b))


a="apple"
print(a)
print(id(a))

print(b)
print(id(b))



a=10
print(id(a))
a=20
print(id(a))

a=[10,20,30,'apple',True]
print(id(a))
print(a)
a.append(1)
print(id(a))
print(a)


datatype 
1. integer - int 
2. decimal - float  
3. string (sequence of character ) => str 
4. Boolean - True / False 
5. None -> no value / return Nothing None Type 
6. list 
7. tuple 
8. set 
9. dictionary (map) dict 
10. complex 


numeric 
1. int 
2. float 
3. complex 

sequence 
1. str 
2. list 
3. tuple 
4. range 

set 

map - key - value pair (dict)

immutable 

int  - whole number (0-9 + , - )
float
tuple  ()
str 

mutable  (2 variable dont share same memory even they hold same values)
list - []
set -set()
dict -{}

ordered , unordered  

ordered  unordered  (set)
list   
tuple 
dict 



a=12.5
print(type(a))

a="12.5"
print(type(a))

a=+10
print(type(a))

a=True
print(type(a))



a=10
b=10
print(id(a))
print(id(b))


a=[1,2,3,4] 
b=[1,2,3,4]
print(id(a))
print(id(b))


a=(1,2,3)
b=(1,2,3)
print(id(a),id(b))


a="apple"
b="apple"
print(id(a),id(b))


a=True
b=True
print(id(a),id(b))


a=[10,20,30]
b=[10,20,30]
print(id(a),id(b)) 


type casting 

 - convert one datatype  to another data type 

1. implicit  (automatic)
2. explicit (manual)

implicit 

a=10
b=12.5

print(a+b)


a=10
b=2 
c=a/b 
print(c)

explicit 

a=10
b=20
print(a+b)


a="10"
b="20"
print(a+b)


a=int("10")
b=int("20")
print(a+b)


a=int("apple") #  ValueError: invalid literal for int() with base 10: 'apple'
print(a)


a=int("+10")
print(a)


a=int("*10")
print(a)


a=int("10.5")  # ValueError: invalid literal for int() with base 10: '10.5'
print(a)

a=float("10.5")  
print(a)

a=int(10.5)
print(a)

# single line commandline 
"""
multiple
line command line
"""


string:
--------

- collection of character/ sequence of character 
- data type : str 

enclosed with sigle quote,double quote,triple quote 

a='apple'
b="Banana"
c="""python is easy to understand
highlevel , interpreted programming language"""

print(a,b,c)

a="apple"
print(a[3])

a=123
print(a[1]) # TypeError: 'int' object is not subscriptable

a=str(123)
print(a[1])

slicing 

[start:end:step]

a="rose is red"
print(a[5:7])
print(a[-6:-4])
print(a[5:]) # till the end
print(a[:5]) # from the begining
print(a[::1]) 
print(a[::2])
print(a[::-1])


method 

a="apple"
print(a.upper())
a="APPLE"
print(a.lower())
a="python is Programming language"
print(a.capitalize())
print(a.title())
print(a.swapcase())

# find()
print("hello world".find('w')) # return index position  if value present
print("hello world".find('Z')) # -1 - value not present 
print("hello world".find('o'))
print("hello world".rfind('o'))
print("hello world".index('w')) # 6
print("hello world".index('z')) # ValueError: substring not found 

a="apple"
print(len(a))
print(a.count('p'))

print(a.startswith('a'))
print(a.startswith('b'))
print(a.endswith('a'))
print(a.endswith('e'))

a=" apple "
print(a)
print(a.strip())
print(a.lstrip())
print(a.rstrip())

a="2026STU001"
print(a.removeprefix('2026'))
print(a.removesuffix('001')) 


a="apple"
print(a.isalnum())
print(a.isalpha())

a="apple"
print(a.zfill(8))

a="rajesh.it@gmail.com"
print(a.partition("."))
print(a.rpartition("."))

a=["apple","orange","banana"]
print("_".join(a))

a='apple_orange_banana'
print(a.split("_"))

a="apple"
for i in a:
   if i in 'aeiou':
      print(i ,"is Vowel")

print('l' in a)

list  
tuple 
set 
dict 

mutable - changable 
ordered - we can access by its index position  (iterable)


list 
- mutable 
- ordered
- allow duplicate 
- Hetrogenous 
- denoted by [] 
eg: 

lst=[10,10.5,True,"apple",10,10,10]


tuple:
- immutable 
- ordered
- hetrogenous 
- allow duplicate
- denoted by ()
eg:

tp=(10,10,10,10.5,True,"apple")
print(tp,type(tp))

tp=(1)
print(tp,type(tp)) # 1 <class 'int'>

tp=(1,)
print(tp,type(tp)) # (1,) <class 'tuple'>
tp=()
print(type(tp)) # <class 'tuple'>

set 
- denoted by {}
- duplicate not allowed 
- mutable
- unordered
- hetrogenous

a={"apple","apple",10,10.5,True}
print(a,type(a))

a={}
print(a,type(a)) # {} <class 'dict'>

a=set()
print(a,type(a))


dictionary 
dict
- denoted by {k:v}
- ordered 
- keys - unique , values allow duplicate 
        note :  key - must be one of the immutable type
- mutable 


eg: 

a={"name":"apple","color":"red"}
print(a)

a={}
print(type(a)) #dict


collection methods:

list 



insert 3 ways 
1. append 
2. extend 
3. insert 

a=[1,2,3,4]

a.append(5)
a.append([6,7])
print(a)

#extend
a=[1,2,3]
b=[4,5,6]
a.extend(b)
print(a)

insert

a=[1,2,3]
a.insert(1,9)
print(a)

a=[1,2,3,4,5]
a.remove(2) # based on value
print(a)

b=a.pop() # remove and return the last element
print(a)
print(b)

print(a.pop(2))
print(a)

a=[10,20,30]
print(a.index(10))
print(a.index(40)) # ValueError: list.index(x): x not in list

a=[10,20,30]
print(len(a))

a=[10,20,10,10,10,10,10]
print(a.count(10)) # count the no of occurance
print(len(a))

a=[10,20,30]
a.clear()
print(a)

del a
print(a) # NameError: name 'a' is not defined 


a=[1,2,3]
b=a
print(b)
b.append(4)
print(a)

a=[1,2,3]
b=a.copy()
b.append(5)
print(a)

a=[8,9,1,6,7,2,3]
a.sort()
print(a)
a.sort(reverse=True)
print(a)

a=["apple","kiwi","potato","orange","banana"]
a.sort()
print(a)
a.sort(reverse=True)
print(a)
a.sort(key=len)
print(a)


a=["apple","kiwi","potato","orange","banana"]
a.reverse()
print(a)


tuple 

a=(1,2,3,3,3,3,3,3)
print(a.count(3))
print(a.index(3))

set (unordered)
a={1,2,3}
a.add(5)
print(a)

remove 
1. remove 
2. pop 
3. discard 

a={1,2,3}
a.remove(2)
print(a)
a.remove(5) # KeyError: 5 

a={1,2,3}
a.discard(2)
print(a)
a.discard(5)
print("test",a) 

v={1,2,3}
print(v.pop())
print(v) 

m={1,2,3,4}
m.update([8])
print(m)

m={1,2,3}
n={3,4,5}
print(m.union(n))
print(m | n)
print(m.intersection(n))
print(m & n)
print(m.difference(n))
print(m-n)
print(m.symmetric_difference(n))
print(m^n)


a={"name":"apple","color":"red","qty":6}
print(a)
a['origini']="india"
print(a)
a['qty']=20
print(a)

m={"name":"apple","color":"red","qty":6}
m.update({'price':200})
print(m)
m.pop('name')
print(m)
m.popitem()
print(m)
print(m.keys())
m.values()
m.items()

for i in m.keys():
    print(i)
