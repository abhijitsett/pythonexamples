from threading import Thread, Lock
from time import sleep

lock_a = Lock()
lock_b = Lock()

def task_1():
    with lock_a:
        print("Task 1 acquired lock_a")
        sleep(1)  # Gives Task 2 time to grab lock_b
        print("Task 1 waiting for lock_b...")
        with lock_b:
            print("Task 1 acquired lock_b")

def task_2():
    with lock_b:
        print("Task 2 acquired lock_b")
        sleep(1)  # Gives Task 1 time to grab lock_a
        print("Task 2 waiting for lock_a...")
        with lock_a:
            print("Task 2 acquired lock_a")

t1 = Thread(target=task_1)
t2 = Thread(target=task_2)

t1.start()
t2.start()

t1.join()
t2.join()
print("Done!")  # This line is never reached
