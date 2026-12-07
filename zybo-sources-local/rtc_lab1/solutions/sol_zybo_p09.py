# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 120
$comment Dictionary example with Ip-Cores using RegBlock
"""
import time,os
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
ip = dict()

for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))  
print(ip)     

ip['bridge'].set_u32(0x1,0x12345678)  # write 0x12345678 to register addr 0x1

print('----- LIST of reg01 values ----')
for i in range(10):
    print('{:08X}'.format(ip['bridge'].get_u32(0x1)))
    time.sleep(0.1)

print('\n-----  Timestamps and for-loop delta times with SLEEP ----')
timestamp = []
for i in range(10):
    timestamp.append(ip['bridge'].get_u32(0x1))
    time.sleep(0.1)

delta = []
for i in range(len(timestamp)-1):
    print(i,timestamp[i])
    delta.append(timestamp[i+1]-timestamp[i])
print(delta)

def wait(number):
    n = 0
    for i in range(number):
        n += 1
    
print('\n----- Timestamps and for-loop delta times with WAIT ----')
timestamp = []
for i in range(10):
    timestamp.append(ip['bridge'].get_u32(0x1))
    wait(100000)

delta = []
for i in range(len(timestamp)-1):
    print(i,timestamp[i])
    delta.append(timestamp[i+1]-timestamp[i])
print(delta)


#=========================================================
#  TODO: 1) analyze the results of the measurements
#        2) determine the max. and min. delta time

max_delta = max(delta)
min_delta = min(delta)
print('Min.delta time in loop = {}ms'.format(min_delta))
print('Max.delta time in loop = {}ms'.format(max_delta))

if os.name == 'posix':
    print('press CTRL-C to terminate...')
while True:
    time.sleep(1)