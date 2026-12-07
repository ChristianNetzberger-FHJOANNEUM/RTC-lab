# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 2060
$comment Determine runtime jitter of for-loop with profiler register
"""
import time
from regBlockEMU import RegBlock  

profiler_addr = 0x200

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    
def profiler(n):
    return ip['bridge'].get_u32(profiler_addr+n)        

# get profiler register value, timetick in multiples of clk cycles = 10ns
number_ts = 100
timestamp = []
for i in range(number_ts):
    timestamp.append(profiler(0))
    time.sleep(0.1)
print(timestamp)

timestamp.pop(0) # remove first element of list, it is a random value

min_ts = min(timestamp)  
max_ts = max(timestamp)
av_ts  = sum(timestamp) // len(timestamp)
print('Min TS:    ',min_ts)
print('Max TS:    ',max_ts)
print('Average TS:',av_ts)
print('Loop overhead = {:3f} usec'.format((av_ts-10000000) / 100))
print('Time jitter   = {:3f} usec'.format((max_ts-min_ts)/100))

while True:
    time.sleep(0.001)