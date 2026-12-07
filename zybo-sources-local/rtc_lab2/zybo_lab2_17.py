# -*- coding: utf-8 -*-
"""
Created on Tue Mar  3 17:24:56 2020

@author: Net
$list 2170
$comment Inter-process communication with Queue application example - Button Scanner

"""
import time,os
from multiprocessing import Process, Queue

from peripherals import Button
from regBlockEMU import RegBlock

def button_scanner(q):
    # TO BE DONE
    pass

if __name__ == '__main__':
      
    q = Queue()
    p = Process(target=button_scanner, args=(q,))
    p.start()
    cnt = 0
    while True:
        val = q.get()
        if cnt % 100==0:
            print('**button = {} '.format(val), end = '\r')    
        cnt += 1
    p.join()
