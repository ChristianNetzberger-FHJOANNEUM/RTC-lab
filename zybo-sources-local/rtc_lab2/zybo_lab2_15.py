# -*- coding: utf-8 -*-
"""
Created on Tue Mar  3 17:14:46 2020

@author: Net
$list 2150
$comment Multiprocessing  Example - Spawn a Process with Queue Communication

"""

from multiprocessing import Process
import os

def info(title):
    print(title)
    print('module name:', __name__)
    print('parent process:', os.getppid())
    print('process id:', os.getpid())

def f(name):
    info('function f')
    print('hello', name)

if __name__ == '__main__':
    info('main line')
    p = Process(target=f, args=('bob',))
    p.start()
    p.join()
    
    import time
    while True:
        time.sleep(1)