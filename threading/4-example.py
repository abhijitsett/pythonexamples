from threading import Thread,main_thread,active_count,enumerate,get_native_id

def display():
    print('native id of the thread ',get_native_id())
    print('main thread details ',main_thread())

    for i in range(4):
        print('hello')

    
t1=Thread(target=display)
print('is thread alive ',t1.is_alive())
t1.start()

print('is thread alive ',t1.is_alive())

print('number of threads ',active_count())
print('number of threads ',enumerate())
