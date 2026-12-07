# -*- coding: utf-8 -*-
"""
Created on Thu Mar 11 23:35:33 2021 

@author: Net
$list 2140
$comment Usage of shadow registers , get slider values and set the leds
"""
import time
from regBlockEMU import RegBlock
from peripherals import Button, Slider 

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
buzzer_addr   = 0x09
buzzer_slice  = (0,2)
slider_addr   = 0x00
slider_slice  = (4,7)
button_addr   = 0x00
button_slice  = (0,3)
led_addr      = 0x01
led_slice     = (0,3)
shadow_regs   = [0]*16  # crete a list of 16 elements, each is zero
 
# create memory mappings for the 2 ip-cores
ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    

class Buzzer():
    def __init__(self,regs,shadow_regs,reg_addr,reg_slice):
        self.regAddr        = reg_addr
        self.regSlice       = reg_slice
        self.regs           = regs
        self.shadow_regs    = shadow_regs
        self.state = False
        self.value = False
        
    def set_state(self,state): # buzzer can be on or off
        self.state = state
        if state:
            self.shadow_regs[self.regAddr] &= ~0x3
            self.shadow_regs[self.regAddr] |= 0x1
        else:
            self.shadow_regs[self.regAddr] &= ~0x3
        self.regs.set_u32(self.regAddr,self.shadow_regs[self.regAddr]) 
        
    def toggle(self):
        if self.regAddr < 0:
            print('negative reg.address')
            return 0
        else:
            self.value = not self.value
            if self.value:
                self.shadow_regs[self.regAddr] |= 0x10
            else:
                self.shadow_regs[self.regAddr] &= ~0x10
            self.regs.set_u32(self.regAddr,self.shadow_regs[self.regAddr]) 

    def get_config(self):
        return self.regs,self.regSlice

class Led():
    def __init__(self,regs,shadow_regs,reg_addr,reg_slice):
        self.regAddr        = reg_addr
        self.regSlice       = reg_slice
        self.regs           = regs
        self.shadow_regs    = shadow_regs
        
    def set(self,value): # led can be on or off
        slice_range = self.regSlice[1] - self.regSlice[0] + 1
        mask  = (1 << slice_range)-1    # calculate mask for the regslice
        self.shadow_regs[self.regAddr] &= ~(mask << self.regSlice[0])
        self.shadow_regs[self.regAddr] |= (value << self.regSlice[0])
        self.regs.set_u32(self.regAddr,self.shadow_regs[self.regAddr])        

    def get_config(self):
        return self.regs,self.regSlice

buzzer  = Buzzer(ip['core'],shadow_regs,buzzer_addr,buzzer_slice)
sliders = Slider(ip['core'],shadow_regs,slider_addr,slider_slice,-1)
leds    = Led(ip['core'],shadow_regs,led_addr,led_slice)

buzzer.set_state(True)
cnt = 0
while True:
    buzzer.toggle()
    status = sliders.get()
    leds.set(status)
    if cnt % 1001 == 0:
        print(shadow_regs)
    cnt += 1    
    time.sleep(0.001)
    