# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 190
$comment  Functions to read buttons and control buzzer
"""
import time

from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core':0x83C10000}
profiler_addr = 0x200
sliders_addr  = 0x0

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

def get_buttons():
    value = ip['core'].get_u32(buttons_addr)
    value &= 0xF
    return value

def set_pmod(val):
    ip['core'].set_u32(pmod_addr,val)
    
def set_leds(val):
    # to be done
    ip['core'].set_u32(led_addr,val)

def set_buzzer(val):
    pass
    # todo

    
#===================================================
#  TODO: 1) read buttons state 
#        2) turn buzzer on when button0 is pushed 
#
pmod_addr = 0x0F
cnt = 0
while True:
    profiler(0)                 # dummy read from profiler register
    sliders = get_sliders()
    set_pmod(sliders)
    set_leds(sliders)
    #todo: set_buzzer when button0 is pushed
    deltatime = profiler(0)     # time difference since dummy read
    if (cnt % 10) == 0:
        print(sliders,end='\r')
        print('sliders = {:X}\r'.format(sliders),end='')
    cnt += 1
    time.sleep(0.1)