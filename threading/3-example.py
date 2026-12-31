from threading import Thread
from time import sleep

videos=['OOP syllabus','constructor','destructor','file handling']

class MyClass(Thread):
    
    def __init__(self):
        super().__init__()
        print('MyClass constructor')
        
    
    def run(self):
        for vid in videos:
            print(f"{vid} is uploading")
            sleep(1)
            print(f"{vid} is uploaded")

t1=MyClass()
t1.start()


