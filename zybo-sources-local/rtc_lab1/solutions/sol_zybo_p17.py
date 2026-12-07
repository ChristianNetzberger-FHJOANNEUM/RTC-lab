# -*- coding: utf-8 -*-
"""
Created on Thu Mar 11 23:35:33 2021 

@author: Net
$list 200
$comment Class definition for peripherals - Example for sliders - create class for buttons

"""
import time
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core':0x83C10000}
profiler_addr = 0x200
sliders_addr  = 0x0
sliders_slice = (4,7)

ip = dict()
 
# create memory mappings for the 2 ip-cores
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    


class Slider():
    def __init__(self,regs,reg_addr,reg_slice,slider_number):
        self.sliderNumber   = slider_number
        self.regAddr        = reg_addr
        self.regSlice       = reg_slice
        self.regs           = regs
    def get_state(self):
        if self.regAddr < 0:
            return 0
        else:
            val = (self.regs.get_u32(self.regAddr) >> self.regSlice[0]) & ((1 << self.regSlice[1])-1)
            if self.sliderNumber < 0:
                return  val & 0xF      
            else:
                return  val & (1<<self.sliderNumber)      

    def get_config(self):
        return self.regs,self.regSlice

slider0 = Slider(ip['core'],sliders_addr,sliders_slice,0) 
slider1 = Slider(ip['core'],sliders_addr,sliders_slice,1)
slider2 = Slider(ip['core'],sliders_addr,sliders_slice,2)
slider3 = Slider(ip['core'],sliders_addr,sliders_slice,3)
sliders = Slider(ip['core'],sliders_addr,sliders_slice,-1)

print(slider0.get_config)

while True:
    sli0 = slider0.get_state()
    sli1 = slider1.get_state()
    sli2 = slider2.get_state()
    sli3 = slider3.get_state()
    sli_all = sliders.get_state()
    print('slider0 = {} slider1 = {} slider2 = {} slider3 = {} all_sliders = {:X}\r'.format(sli0,sli1,sli2,sli3,sli_all),end='')
    time.sleep(0.1)
    
#====================================================================================
#  TODO:  1) create a similar class for the buttons
#         2) printout the button states   
#         3) Detect a Button Push and a Button Release Event
#         4) Output a short (your choice) Buzzer Beep when a Button Push is deteted  
#
    