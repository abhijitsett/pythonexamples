import sys

def format_traceback(exc_type,exc_value,exc_trace):
    print("Something went wrong")
    print(exc_type)
    print(exc_value)
    print(list(exc_trace))

sys.excepthook=format_traceback

def display():
    print(10+'hello')

display()