# -*- coding: utf-8 -*-
"""
Created on Thu Mar 11 23:35:33 2021 

@author: Net
$list 2130
$comment Class definition for peripherals - Example for sliders  
"""
import time
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200
sliders_addr  = 0x0
sliders_slice = (4,7)

 
# create memory mappings for the 2 ip-cores
ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    

class Slider():
    def __init__(self,regs,reg_addr,reg_slice,slider_number):
        self.sliderNumber   = slider_number
        self.regAddr        = reg_addr
        self.regSlice       = reg_slice
        self.regs           = regs

    def get(self):
        if self.regAddr < 0:
            return 0
        else:
            slice_range = self.regSlice[1] - self.regSlice[0] + 1
            mask  = (1 << slice_range)-1    # calculate mask for the regslice
            val   = self.regs.get_u32(self.regAddr)
            val >>= self.regSlice[0] # shift right to zero position
            val &=  mask             # mask the value with the slice-range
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

print('slider0 configuration = ',slider0.get_config)

while True:
    sli0 = slider0.get()
    sli1 = slider1.get()
    sli2 = slider2.get()
    sli3 = slider3.get()
    sli_all = sliders.get()
    print('slider0 = {} slider1 = {} slider2 = {} slider3 = {} all_sliders = {:X}\r'.format(sli0,sli1,sli2,sli3,sli_all),end='')
    time.sleep(0.1)
    
#====================================================================================
#  TODO:  Repeat the Class definition for the Buttons and LEDs
    