oops - object oriented programming

- Structured , real world entity 

class : Blueprint 
object : instance of class 
method: normal function inside the class 
variable/attribute  


class Fruits:
    name="apple"
    color="Red"


print(Fruits.name)
print(Fruits.color)
Fruits.qty=30
print(Fruits.qty)

# name: Apple color = Red qty= 30 
print(f"Name {Fruits.name} color  {Fruits.color} Qty {Fruits.qty}")



class Vegetable:
    name="Brinjal"
    color="purple"

v=Vegetable()
print(v.name)
print(v.color)
v.qty=30
print(v.qty)
setattr(v,'origin','India')
print(v.origin)
print(getattr(v,"name"))


# methods 
1. instance - self 
2. classmethod '@'
3. staticmethod

#1. instance - self 
class Test:
    def display(self):
        print("this is example for class")

t=Test()
t.display()

# constructor
    # - it automatically called when object is created 
    # - __init__()


class Vehicle():
    def __init__(self,brand,color):
        self.brand=brand
        self.colr=color

    def display(self,price):
        print("Brand",self.brand)
        print("color",self.colr)
        print("price",price)

v=Vehicle('tata',"red")
v.display("1l")


2. classmethod 

class Flower:
    name="jasmine"
    color="white"

    @classmethod
    def display(a):
        print(a.name)
        print(a.color)

f=Flower()
f.display()


class Calculation:
    @staticmethod
    def add(a,b):
        print(a+b)

c=Calculation()
c.add(10,20)

Pillars of OOPs 
1. Encapsulation
2. Polymorphism
3. Abstraction
4. Inheritance 

1. Encapsulation 
    - bind data together 
    - process of combining data and methods into a single unit 
    eg: Class 

access specifier 
    - public ( anyone can access ) - eg:  transportation 
    - protected ( class and inherrited class)  prefix:(_) 
    - private ( within the class ) eg: OTP  prefix( __ )


to access private variable 
we have 2 ways 
    1. name mangling  (_classname__privatevariable)
    2. getter and setter method 

class Userprofile:
    def __init__(self,uname,mbl,pwd):
        self.uname=uname
        self._mbl=mbl
        self.__pwd=pwd

    def get_password(self):
        print("password",self.__pwd)

    def set_password(self,new_pwd):
        self.__pwd=new_pwd

up=Userprofile("sowmy",8908908909,'sowmy@123')
print(up.uname)
print(up._mbl)
print(up._Userprofile__pwd)
up.get_password()
up.set_password(123456)
up.get_password() 

# inheritance:
    one class acquires the properties and methods of another class . 

    1. single inheritance
    2. multi level inheritance
    3. multiple inheritance 
    4. hierarchical inheritance 
    5. hybrid  

1. single inheritance 
- to avoid code repetation 

parent class (base/super class )
child class (derived class)

class Parent:
    def display(self):
        print("I am Parent")

class Child(Parent):
    def display_child(self):
        print("I am Child")

c=Child()
c.display()
c.display_child()

2. multiple inheritance 
=> multiple parents and single child 

class Father:
    def father_display(self):
        print("Father")

class Mother:
    def mother_display(self):
        print("Mother")

class Child(Father,Mother):
    def display(self):
        print("Child")

c= Child()
c.display()
c.mother_display()
c.father_display()


3. hierarchical 
: 1 parent many child 

class Animal:
    def make_sound(self):
        print("Animals makes sounds")

class Dog(Animal):
    def barks(self):
        print("Dog says bow bow")

d=Dog()
d.make_sound()
d.barks()

class Cat(Animal):
    def meow(self):
        print("Cat says Meoooow")

c=Cat()
c.make_sound()
c.meow()


class Grandparent:
    def g_display(self):
        print("Gparent")

class Parent(Grandparent):
    def p_display(self):
        print("Parent")

class Child(Parent):
    def c_display(self):
        print("child")

class GrandChild(Child):
    def gc_display(self):
        print("Grand child")
gc=GrandChild()
gc.g_display()
gc.p_display()
gc.c_display()
gc.gc_display()


3. Polymorphism 
- same name different behaviour 
- overloading 
- overriding 


- overloading 
class Calculation:
    def add(self,a,b,c=0):
        print(a+b+c)

c=Calculation()
c.add(1,2)
c.add(1,2,5)

- overriding (runtime polymorphism)

class Parent:
    def display(self):
        print("Parent")

class Child(Parent):
    def display(self):
        super().display()
        print("Child")

c=Child()
c.display()

# Abstraction 
- hiding unnecessary implementation ,
- show only necessary information 

from abc import ABC,abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def engine_start(self):
        pass 

    def v_display(self):
        print("Vehicle")

class Car(Vehicle):
    def __init__(self,brand,color):
        self.brand=brand 
        self.color=color 

    def display(self):
        print(f" Brand is { self.brand} Color is {self.color}") 

    def engine_start(self):
        print("Engine Started...........")

c=Car("Tata","red")
c.display()
c.engine_start()
c.v_display()


magic method  (Dunter method)

__init__ 
__add__
__sub__
__mul__
__eq__
__gt__
__lt__  



class Calculation:
    def __init__(self,a):
        self.a=a

    def __add__(self,b):
        return self.a + b.a

    def __gt__(self,b):
        return self.a > b.a

c=Calculation(5)
d=Calculation(3)
print(c + d)  
print(c>d)


class Calculation:
    def __init__(self,a):
        self.a=a

    def __add__(self,b):
        return self.a * b.a

c=Calculation(5)
d=Calculation(3)
print(c + d)

# Hybrid inheritance

class Grandparent:
    def __init__(self):
        print("Grandfather")

class Father(Grandparent):
    def __init__(self):
        super().__init__()
        print("father")

class Mother(Grandparent):
    def __init__(self):
        super().__init__()
        print("mother")

class Child (Father,Mother):
    def __init__(self):
        super().__init__()
        print("child")

c=Child()
print(Child.__mro__)
