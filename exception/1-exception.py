
num1=int(input("Enter the 1st number"))
num2=int(input("Enter the 1st number"))

try:
    div=num1/num2
    print(div)
except ZeroDivisionError:
    print("Zero division error happened")
else:
    print("Executed all")
finally:    
    print("Finally block")
