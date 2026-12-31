import sys

num1=int(input("Enter the 1st number"))
num2=int(input("Enter the 1st number"))

try:
    div=num1/num2
    print(div)
#except Exception:
#    print(sys.exc_info()[0]) # class name
#    print(sys.exc_info()[1]) # exception information
except Exception as var:
    print(var.__class__) # class name

print("rest code")