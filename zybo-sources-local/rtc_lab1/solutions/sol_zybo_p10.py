# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 130
$comment RegBlock example with dma bridge - reading profiler time stamps

"""
import time,os

from regBlockEMU import RegBlock 

ip_dict = {'bridge': 0x43C00000, 'core':0x83C10000}

ip = dict()

for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    
print(ip)     

ip['bridge'].set_u32(0x1,0x12345678)

# get profiler register value, timetick in multiples of clk cycles = 10ns
reg_addr = 0x200


timestamp = []
for i in range(10):
    timestamp.append(ip['bridge'].get_u32(reg_addr))
    time.sleep(0.1)


print(timestamp)

#=============================================================================================
#
#  TODO:  determine the min, max and average delta times of the "for-loop" iterations in usec 

min_delta = min(timestamp[1:])   # exclude first item in list
max_delta = max(timestamp[1:])   # exclude first item in list
mean_delta = sum(timestamp[1:])/len(timestamp[1:])

print('Min  delta = {:f}ms'.format(min_delta/100000))
print('Max  delta = {:f}ms'.format(max_delta/100000))
print('Mean delta = {:f}ms'.format(mean_delta/100000))

if os.name == 'posix':
    print('press CTRL-C to terminate...')
while True:
    time.sleep(1)