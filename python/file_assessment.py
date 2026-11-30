1.
try:
 print(10 / 0)
except ZeroDivisionError:
 print("Cannot divide")

# B) Cannot divide

2.  Which block is executed whether an exception occurs or not?
try: 
  x = 10
finally:
  print("Finished")
# C) finally

3. 

try:
 num = int("abc")
except ValueError:
 print("Invalid number")

C) Invalid number 

Q4. What is the purpose of the raise keyword?

B) To create or trigger an exception

5.

try:
 print("Start")
except ValueError:
 print("Error")
else:
 print("Success")
# C) Start then Success

6. 
Q6. Which exception is raised when a dictionary key does not exist?
data = {"name": "Arun"}
print(data["age"])

# KeyError: 'age' 

7. 
def check_age(age):
 if age < 0:
    raise ValueError("Age cannot be negative")
check_age(-5)

# B) ValueError is raised 

8.
with open("data.txt", "w") as f:
 f.write("Hello\nWorld")
with open("data.txt", "r") as f:
 lines = f.readlines()
 print(len(lines))
 # 2
 