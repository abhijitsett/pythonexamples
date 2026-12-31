from threading import *
from time import sleep

myLock=RLock()

def getFirstLine():
    myLock.acquire()
    print('First line')
    myLock.release()    

def getSecondLine():
    myLock.acquire()
    print('Second line')
    myLock.release()    




def main():
    myLock.acquire()
    getFirstLine()
    getSecondLine()
    myLock.acquire()

    
t1=Thread(target=main)
t1.start()
t2=Thread(target=main)
t2.start()