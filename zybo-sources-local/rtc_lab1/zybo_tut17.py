# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 120
$comment Dictionary example with Ip-Cores using RegBlock
"""
import time
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
ip = dict()

for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))  
print(ip)     

ip['bridge'].set_u32(0x1,0x12345678)  # write 0x12345678 to register addr 0x1

for i in range(10):
    print('{:08X}'.format(ip['bridge'].get_u32(0x1)))
    time.sleep(0.1)

timestamp = []
for i in range(10):
    timestamp.append(ip['bridge'].get_u32(0x1))
    time.sleep(0.1)

delta = []
for i in range(len(timestamp)-1):
    print(i,timestamp[i])
    delta.append(timestamp[i+1]-timestamp[i])
print(delta)

#=========================================================
#  TODO: 1) analyze the results of the measurements
#        2) determine the max. and min. delta time

while True:
    time.sleep(1)