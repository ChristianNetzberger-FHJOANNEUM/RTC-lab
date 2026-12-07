# -*- coding: utf-8 -*-
"""
Created on Thu Mar 11 23:20:19 2021

@author: Net
$list 2080
$comment  matplotlib demo - plot a sinewave on X11 display
"""
import math
import os
import matplotlib
if os.name == 'posix':
    matplotlib.use('TkAgg')
from matplotlib import pyplot as plt 
import numpy as np

# create a numpy array with 100 elements from 0 to 99
timeticks = np.arange(0,100)
timeticks = timeticks * 2*np.pi/20 # multiply all elemts by 2*pi / 20
print('\ntype of timeticks   = ',type(timeticks))
print('\nshape of timeticks   = ',timeticks.shape)
print('\ncontent of timeticks = \n',timeticks)


sinewave = np.sin(timeticks)  # compute sine function for all elements
print('\ncontent of sinewave = \n',timeticks)

# plot the two numpy -arrays  timeticks = x-axis   sinewave = y-axis
plt.plot(timeticks, sinewave)
plt.show()

#=======================================================================
#
#  TODO:  add a function to plot the image, when a ZYBO button is pressed
#