# -*- coding: utf-8 -*-
"""
Created on Thu Mar 10 12:52:56 2022

@author: Net
"""

class Slider():
    def __init__(self,regs,shadow_regs,reg_addr,reg_slice,slider_number):
        self.sliderNumber   = slider_number
        self.regAddr        = reg_addr
        self.shadow_regs    = shadow_regs
        self.regSlice       = reg_slice
        self.regs           = regs

    def get(self):
        if self.regAddr < 0:
            return 0
        else:
            slice_range = self.regSlice[1] - self.regSlice[0] + 1
            mask  = (1 << slice_range)-1    # calculate mask for the regslice
            val   = self.regs.get_u32(self.regAddr)
            self.shadow_regs[self.regAddr] = val
            val >>= self.regSlice[0] # shift right to zero position
            val &=  mask             # mask the value with the slice-range
            if self.sliderNumber < 0:
                return  val & 0xF      
            else:
                return  val & (1<<self.sliderNumber)      

    def get_config(self):
        return self.regs,self.regSlice

class Button():
    def __init__(self,regs,shadow_regs,reg_addr,reg_slice,button_number):
        self.buttonNumber   = button_number
        self.regAddr        = reg_addr
        self.shadow_regs    = shadow_regs
        self.regSlice       = reg_slice
        self.regs           = regs

    def get(self):
        if self.regAddr < 0:
            return 0
        else: # extract the slice range from the register value
            slice_range = self.regSlice[1] - self.regSlice[0] + 1
            mask  = (1 << slice_range)-1    # calculate mask for the regslice
            val   = self.regs.get_u32(self.regAddr)
            #print('button',val)
            self.shadow_regs[self.regAddr] = val
            val >>= self.regSlice[0] # shift right to zero position
            val &=  mask             # mask the value with the slice-range
            #print('button',val)
            if self.buttonNumber < 0:
                return  val & 0xF      
            else:
                return  val & (1<<self.buttonNumber)      

    def get_config(self):
        return self.regs,self.regSlice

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

class LuxMeter():
    def __init__(self,regs,shadow_regs,reg_addr):
        self.regAddr        = reg_addr
        self.shadow_regs    = shadow_regs
        self.regs           = regs

    def start(self):
        self.regs.set_u32(self.regAddr,1)

    def get(self):
        luxvalue = self.regs.get_u32(self.regAddr)
        self.shadow_regs[self.regAddr] = luxvalue
        return luxvalue
    
class Display():    
    def __init__(self,regs,shadow_regs,reg_addr,bcd_mode):
        self.regAddr        = reg_addr
        self.shadow_regs    = shadow_regs
        self.regs           = regs
        self.bcd_mode       = bcd_mode
    
    def set_mode(self,bcd_mode):
        self.bcd_mode = self.mode
        
    def set(self,value):
        if self.bcd_mode:
            value, blankmask = self._bin2bcd(value)
        self.regs.set_u32(self.regAddr,value)
        self.regs.set_u32(self.regAddr+1,blankmask << 8)
        
    def _bin2bcd(self,binval):
        bcd_code = 0
        blank_mask = 0
        for i in range(8):
            decival = binval % 10
            if (decival == 0) & (i>0): # do not blank position 0
                blank_mask = blank_mask | (1 << i)
            else:
                blank_mask = 0
            decival = decival << (4*i)  # shift by 4*i positions = multiply by 16**i
            bcd_code += decival  
            binval //= 10
        return bcd_code,blank_mask   
