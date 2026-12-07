# -*- coding: utf-8 -*-
"""
Created on Thu Mar 11 23:20:19 2021

@author: Net
$list 2100
$comment  matplotlib demo - plot a histogram of time.sleep() jitter on the X11 display
"""
import os
import matplotlib
if os.name == 'posix':
    matplotlib.use('TkAgg')
from matplotlib import pyplot as plt 
import numpy as np

plt.style.use('seaborn')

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

# convert list into numpy array -------------------
ts = np.array(timestamp)
ts = ts // 100  # convert to usec

plt.title('Analysis of Loop Iteration Times')
plt.xlabel('loop iteration time in usec')

# plot the two numpy -arrays  timeticks = x-axis   sinewave = y-axis
plt.hist(ts, bins = 50, alpha = 0.5) # alpha makes the plot partly transparent
plt.show()

