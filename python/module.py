module.py 
    - its a normal py file which may contain variables, functions or classes 

types:
    -  built-in , math,datetime 
    -  user-defined 
    -  external (numby, pandas) we can install and then we can use - pip install numpy  (python package installer)


built in 

import math 

print(math.factorial(5))
print(math.sqrt(25))
print(math.ceil(5.1))
print(math.floor(5.1))

from math import sqrt 

print(sqrt(25))

import datetime as t

c_time=t.datetime.now()
print(t.datetime.now())
print(t.datetime.time(c_time)) 


import calculation as c 

print(c.add(100,200))
print(c.mul(100,200))





