Q1. What is the output?
a = 10 
b = a 
a = 20 
print(a, b)

B) 20 10

Q2. What is the output?
x = 10 
y = 3 
print(x // y + x % y)

B) 4

Q3. What will be the output? 
print(bool("False"))

B) True

Q4. What is the output?
a = 10 
b = 10.0 
print(a == b, a is b)

C) True False


Q5. What will happen? 
x = int("10.5") 
print(x)
# ValueError: invalid literal for int() with base 10: '10.5'

Q6. What is the output? 
x = 5 
x += 3 * 2 
print(x)
# 11

7.
print(type(10 / 2))
# <class 'float'>

8. 
x = None 
print(x == False, x is None)
# False True

9. 
print(2 ** 3 ** 2)
# 512 

10.
a = 10 
b = 20 
print(a > 5 and b < 15 or a == 10)
# true

11.
s = "Python" 
print(s[-2::-2])
# otP

12.
s = "programming" 
print(s.count("m"))
# 2 

13. 
s = "Python Programming" 
print(s.replace("P", "J", 1))
# Jython Programming

14. 
s = "hello"
print(s[::-1])
# olleh 

15. 
x = "123" 
print(x.isdigit(), x.isalpha())
# True False 

16. 
a = [1, 2, 3] 
b = a 
b.append(4) 
print(a)
# [1, 2, 3, 4]

17. 
a = [10, 20, 30, 40] 
print(a[1:3])
# [20, 30] 

18.
a = [1, 2, 3] 
a.insert(1, 100) 
print(a)

# [1, 100, 2, 3]


19. 

a = [1, 2, 2, 3, 3, 3] 
print(len(set(a)))
#3

20. 
t = (10, 20, 30) 
t[0] = 100
# TypeError: 'tuple' object does not support item assignment 

21.
d = {"a": 10, "b": 20} 
print(d.get("c", 30))
# 30 

22. 
a = [1, 2, 3] 
print(a.pop(), a)

# 3 [1, 2]

23. 
a = [1, 2, 3] 
b = a.copy() 
b.append(4) 
print(a)

# [1, 2, 3]

24. 

a = {1, 2, 3} 
b = {3, 4, 5} 
print(a & b)

# {3}

25.

d = {"x": 1, "y": 2} 
d.update({"x": 100, "z": 3}) 
print(d)
# {'x': 100, 'y': 2, 'z': 3} 

26. 
for i in range(1, 6):    
    if i == 3:        
        continue    
    print(i, end=" ")

# 1 2 4 5 

27. 
for i in range(5):    
    if i == 3:        
        break 
    else:    
        print("Completed")

# Completed
# Completed
# Completed


28. 
x = 0 
while x < 5:    
    x += 2
print(x)

# 6 

29.
for i in range(2):    
    for j in range(3):        
        print(i + j, end=" ")
# A) 0 1 2 1 2 3

30. 
x = 10 
if x > 5:    
    if x < 10:        
        print("A")    
    else:        
        print("B") 
else:    
    print("C")

# B) B

31.

total = 0 
for i in range(1, 5):    
    total += i    
    if total > 5:        
        break 
print(total)
# A) 6

32. 
for i in range(10, 0, -3):    
    print(i, end=" ")

# A) 10 7 4 1

33. 
x = 5 
for i in range(3):    
    x *= 2 
print(x)

# C) 40 

34. 
for i in range(1, 4):    
    print(i * "*")

#A) *, **, *** (each on a new line)

35. 
x = 1 
while x < 10:
    x *= 2 
print(x)
# C) 16

36. 
def add(a, b=5):    
    return a + b 
print(add(10))

# B) 15

37.
def test():    
    x = 10 
    
print(test())
# C) None

38.
def fun(a, b):    
    return a * b 
print(fun(b=4, a=3))
# B) 12

39. 
def sample(*args):    
    return sum(args) 
print(sample(1, 2, 3, 4))

# B) 10

40. 
def display(**kwargs):    
    print(kwargs["name"]) 
display(name="Python", age=10)

# A) Python 

41. 
x = 100 
def test():   
     x = 50 
test() 
print(x)
# B) 100 

42. 
def calculate(x):    
    x += 10    
    return x 
a = 20 
print(calculate(a), a)

# C) 30 20 

43. 

def fun(a, b, c=10):    
    return a + b + c 
print(fun(1, 2, c=5))
# C) 8

44. 
def test(a, b=[]):    
    # Python does not create a new empty list. It reuses the previous list.
    b.append(a)    
    return b 
print(test(1)) 
print(test(2))
# B) [1] then [1, 2]

45.

def outer():    
    x = 10    
    def inner():        
        return x    
    return inner() 
print(outer())

# B) 10 

46. 
def fun(n):   
    if n == 0:        
        return 1    
    return n * fun(n - 1) 
print(fun(4))

# C) 24


47.
square = lambda x: x ** 2 
print(square(5))
# B) 25

48.
def fun():    
    print("Hello")    
    return "Python" 
x = fun() 
print(x)
# B) Hello then Python

49.

def test(a):    
    return a > 10 
print(test(10))

# B) False

50. 
def modify(lst):    
    lst.append(100)    
    lst = [1, 2, 3]    
    return lst 
a = [10, 20] 
print(modify(a)) 
print(a)

# B) [1, 2, 3] then [10, 20, 100]