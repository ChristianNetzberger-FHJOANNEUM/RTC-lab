# -*- coding: utf-8 -*-
"""
Created on Thu Mar 11 23:20:19 2021

@author: Net
$list 180
$comment  matplotlib demo - display image - X11 output on ZYBO
"""

import os
import matplotlib
if os.name == 'posix':
    matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib import image
from matplotlib import pyplot as plt 

# load image as pixel array
image = image.imread('python_logo.png')
# summarize shape of the pixel array
print(image.dtype)
print(image.shape)
# display the array of pixels as an image

#plt.imshow(image)
#plt.show()

#=======================================================================
#
#  TODO:  add a function to plot the image, when a ZYBO button is pressed
#
import time
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core':0x83C10000}
profiler_addr = 0x200
buttons_addr  = 0x0
sliders_addr  = 0x0
led_addr      = 0x1

ip = dict()
# create memory mappings for the 2 ip-cores
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    
def profiler(n):
    return ip['bridge'].get_u32(profiler_addr+n)         

def get_sliders():
    value = ip['core'].get_u32(sliders_addr)
    value >>= 4
    value &= 0xF
    return value

def set_pmod(val):
    ip['core'].set_u32(pmod_addr,val)
    
def set_leds(val):
    # to be done
    ip['core'].set_u32(led_addr,val)
    
def get_buttons():
    value = ip['core'].get_u32(buttons_addr)
    value &= 0xF
    return value

print('PUSH any button to display image!')
while True:
    buttons = get_buttons()
    if buttons:
        print('BUTTON pushed!!  preparing to show image...')
        plt.imshow(image)
        plt.show()
    time.sleep(0.1)