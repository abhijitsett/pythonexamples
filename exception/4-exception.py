
class InvalidNumber(Exception):
    def __init__(self) :
        print("Invalid number")

try:
    num1=int(input("Enter number"))
    if num1 < 0:
        raise InvalidNumber
except InvalidNumber as var:
    print(var,end="")
print("Other code")