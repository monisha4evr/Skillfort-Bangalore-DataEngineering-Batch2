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

