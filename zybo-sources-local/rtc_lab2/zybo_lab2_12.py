# -*- coding: utf-8 -*-
"""
Created on Sat Feb 22 20:15:31 2020

@author: Net
$list 2120
$comment performance analysis of Fourier Transform - Matplotlib Animation
"""

import random
import numpy as np
import matplotlib
import os
if os.name == 'posix':
    matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
#from matplotlib.animation import FuncAnimation
from matplotlib import animation
import time

#print(plt.style.available)
plt.style.use('dark_background')
"""
['seaborn-paper', 'dark_background', 'ggplot', 'seaborn-muted', 'seaborn-whitegrid', 'seaborn-darkgrid', 'seaborn-dark', 'seaborn-colorblind', 
 'seaborn-notebook', 'seaborn-poster', 'seaborn-ticks', 'seaborn-white', '_classic_test', 'seaborn-talk', 'seaborn-pastel',
 'tableau-colorblind10', 'seaborn-bright', 'classic', ' bmh', 'seaborn', 'fivethirtyeight', 'grayscale', 'Solarize_Light2', 
 'seaborn-dark-palette', 'seaborn-deep', 'fast']
"""
fig = plt.figure()
ax1 = fig.add_subplot(1,1,1)

def perf(i):
    exec_times=[]
    for k in range(100):
        t_start = time.time()*1e6
        rate = 1024.0*8
        t = np.arange(0, 1, 1/rate)
        x = np.sin(2*np.pi*4*t) + np.sin(2*np.pi*7*t) + np.random.randn(len(t))*0.2
        p = 20*np.log10(np.abs(np.fft.rfft(x)))
        f = np.linspace(0, rate/2, len(p))
        t_stop = time.time()*1e6
        exec_times.append(t_stop-t_start)
        if k==0:
            print("{}-point FFT Exec time={}us".format(len(t),round(t_stop-t_start)))
    
    ax1.clear()
    if os.name == 'posix':
        x_range = 50000
        x_bins = 500
    else:
        x_range = 5000
        x_bins = 50
    bins = np.arange(00000, x_range, x_bins) # fixed bin size
    ax1.set_xlim([00000, x_range])
    ax1.set_xlabel('exec. times in usec')
    
    ax1.hist(exec_times, bins=bins, alpha=0.5)
    #ax1.plot(f, p)

ani = animation.FuncAnimation(fig, perf, interval=1000)
plt.show() 
