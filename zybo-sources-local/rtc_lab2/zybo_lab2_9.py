# -*- coding: utf-8 -*-
"""
Created on Thu Mar 11 23:20:19 2021

@author: Net
$list 2090
$comment  matplotlib demo - plot a histogram of sinewave samples on the X11 display
"""
import os
import matplotlib
if os.name == 'posix':
    matplotlib.use('TkAgg')
from matplotlib import pyplot as plt 
import numpy as np

plt.style.use('seaborn')

# create a numpy array with 100 elements from 0 to 99
timeticks = np.arange(100)
timeticks = timeticks * 2*np.pi/20 # multiply all elements by 2*pi / 20

sinewave = np.sin(timeticks)  # compute sine function for all elements
#print('\ncontent of sinewave = \n',timeticks)

# plot the two numpy -arrays  timeticks = x-axis   sinewave = y-axis
plt.hist(sinewave) # alpha makes the plot partly transparent
plt.show()

# create a numpy array with 100 elements from 0 to 999
timeticks = np.arange(1000)
timeticks = timeticks * 2*np.pi/19.23 # multiply all elements by 2*pi / 19.23

sinewave = np.sin(timeticks)  # compute sine function for all elements

# plot the two numpy -arrays  timeticks = x-axis   sinewave = y-axis
plt.hist(sinewave, bins = 50, alpha = 0.5) # alpha makes the plot partly transparent
plt.show()

