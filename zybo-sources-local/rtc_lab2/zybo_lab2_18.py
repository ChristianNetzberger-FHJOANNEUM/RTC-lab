# -*- coding: utf-8 -*-
"""
Created on Tue Mar  3 17:24:56 2020

@author: Net
$list 2180
$comment Inter-process communication with Queue application example - Dummy Function of Button Scanner

"""
import time,os
from multiprocessing import Process, Queue

def button_scanner(q):
    print("start scanning buttons")
    print('parent process:', os.getppid())
    print('process id:', os.getpid())
    button_val=0
    while True:
        button_val = (button_val+1)%10000
        q.put(button_val)
        time.sleep(0.001)

if __name__ == '__main__':
    q = Queue()
    p = Process(target=button_scanner, args=(q,))
    p.start()
    while True:
        val = q.get()
        if val % 1000==0:
            print(val)    
    p.join()
