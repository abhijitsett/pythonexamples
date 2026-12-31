from threading import Thread

def display(n,msg):
    for i in range(n):
        print(msg)

def display2(n):
    for i in range(n):
        print("hello")

print('Thread 1')
t1=Thread(target=display,args=(5,"hello"))
t1.start()

print('Thread 2')
t2=Thread(target=display,kwargs={'n':5,'msg':"hello"})
t2.start()

print('Thread 3')
t3=Thread(target=display2,args=(5,))
t3.start()

print('Thread 4')
t4=Thread(target=display2,kwargs={'n':5})
t4.start()

for i in range(10):
    print('Main thread')
