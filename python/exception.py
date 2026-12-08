Exception :
error that occurs when program running

Exception handling :
    - handle runtime errors  without stopping the entire program unexpectedly 


a=10
b=0
print(a/b) # ZeroDivisionError: division by zero 


why Exception handling?
=> Handle runtime Errors 
=> display user understanble message
=> prevents unexpected Termination

try - code that may cause error 
except - handle the exception 
else - executes if no exception occurs 
finally - Runs everytime
raise - creating custom error 


type of exception handling 
1. generic exception (Exception)
2. Specific Exception (ZeroDivisionError, ValueError, TypeError)

try :
    a=10
    b=0
    print(a/b)

except ZeroDivisionError:
    print("Cannot divide by Zero")

try :
    a=10
    b=10
    print(a/b)

    a='apple'
    print(a+5)
except ZeroDivisionError,TypeError:
    print("Error Occured")


try :
    a=10
    b=10
    print(a/b)

    a='apple'
    print(a+5)
except ZeroDivisionError:
    print("0 division")
except TypeError:
    print("Typeerrorrrr")


try :
    a=int("apple")

    a=10
    b=0
    print(a/b)

    a='apple'
    print(a+5)
except Exception as e:
    print("Error",e)



try:
    print(int("10"))
except ValueError:
    print("Value error")
else:
    print("No error")
finally:
    print("I run every time")

raise in 2 ways 
1. raise existing error 


age=1
if age<18 :
    raise ValueError("Age must be above 18")
else:
    print("Eligible")


class AgeLimit(Exception):
    pass 

def checkage(age):
    if age<18:
        raise AgeLimit("Below 18")

try:
    checkage(1)
except Exception as e:
    print(e)







