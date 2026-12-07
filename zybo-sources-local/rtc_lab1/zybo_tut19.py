# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 140
$comment Determine runtime jitter of for-loop with profiler register
"""
import time
from regBlockEMU import RegBlock  

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200
ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    
def profiler(n):
    return ip['bridge'].get_u32(profiler_addr+n)        

# get profiler register value, timetick in multiples of clk cycles = 10ns
timestamp = []
for i in range(10):
    timestamp.append(profiler(0))
    time.sleep(0.1)
print(timestamp)

#===================================================
#  TODO: 1) Determine the runtime jitter of the for-loop
#        
#
cnt = 0
while True:
    ip['core'].set_u32(0x5,cnt)
    cnt += 1

    time.sleep(0.001)