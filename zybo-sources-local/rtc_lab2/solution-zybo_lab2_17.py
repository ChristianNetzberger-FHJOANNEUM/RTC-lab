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
    print("start scanning buttons")
    print('parent process:', os.getppid())
    print('process id:', os.getpid())
    button_val=0
    ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
    button_addr   = 0x00
    button_slice  = (0,3)
    shadow_regs   = [0]*16
     
    # create memory mappings for the 2 ip-cores
    ip = dict()
    for i,key in enumerate(ip_dict):
        ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))

    button0 = Button(ip['core'], shadow_regs,button_addr,button_slice,0) 
    print(button0, button0.get())
    while True:
        button_val = button0.get()
        q.put(button_val)
        time.sleep(0.001)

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
