# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 170
$comment read button state and output on leds and console
"""
import time
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core':0x83C10000}
profiler_addr = 0x200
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
    value = ip['core'].get_u32(sliders_addr)
    return value
    
#=========================================================================================
#  TODO: 1) instead of sliders, read button state and output values on console and on leds
#
pmod_addr = 0x0F
cnt = 0
while True:
    profiler(0)                 # dummy read from profiler register
    buttons = get_buttons()
    set_pmod(buttons)
    set_leds(buttons)
    deltatime = profiler(0)     # time difference since dummy read
    if (cnt % 10) == 0:
        print(buttons,end='\r')
        print('buttons = {:X}\r'.format(buttons),end='')
    cnt += 1
    time.sleep(0.1)