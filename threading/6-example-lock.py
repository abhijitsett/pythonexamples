from threading import *
from time import sleep



def task(lock,msg):
    lock.acquire()
    for i in range(2):
        print(msg)
        sleep(2)
    lock.release()
    lock.acquire()
    for i in range(4):
        print(i)
    lock.release()    


myLock=Lock()

t1=Thread(target=task,args=(myLock,"Hello"))
t2=Thread(target=task,args=(myLock,"World"))

t1.start()
t2.start()