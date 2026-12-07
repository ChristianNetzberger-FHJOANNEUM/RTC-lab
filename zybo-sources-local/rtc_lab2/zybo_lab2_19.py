# -*- coding: utf-8 -*-
"""
Created on Tue Mar  3 18:37:04 2020

@author: Net
$list 2190
$comment Interprocess communication with shared memory
"""

from multiprocessing import Process, Value, Array

def f(n, a):
    n.value = 3.1415927
    for i in range(len(a)):
        a[i] = -a[i]

if __name__ == '__main__':
    num = Value('d', 0.0)
    arr = Array('i', range(10))

    p = Process(target=f, args=(num, arr))
    p.start()
    p.join()

    print(num.value)
    print(arr[:])
    
    import time
    while True:
        time.sleep(0.1)