
age=int(input("Enter the age"))

try:
    if age < 0:
        raise ValueError
    print("Age is ",age)
except ValueError:
    print("Value error")