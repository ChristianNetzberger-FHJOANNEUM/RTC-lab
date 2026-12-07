# -*- coding: utf-8 -*-
"""
Created on Thu Mar 10 12:52:56 2022

@author: Net
"""

import mmap, os

#==========================================================================================
#  class Mem():
#
#  Read the file 'ip_cores.txt' which contains a dictionary 'ip_settings' of IP-Cores
#  This dictioary is exported from the PlatformGUI application and contains all
#  IP-cores in the FPGA. Each core has a unique name 'core-name' and a base_address.
#
#  Example: {'43C00000': ['dma', 'axi', '32', 'D:\\HDL\\ip_repo\\axi_dma_bridge'], 
#            '83C10000': ['regs', 'reg', '16', 'D:\\HDL\\ip_repo\\sbus_rtc_lib'] }
#
#  the first  ip-core name is 'dma', its physical address is 0x43C00000
#  the second ip-core name is 'regs',its physical address is 0x83C10000
#
#  Create memory mappings for these ip-cores and store them in the dictionary "self.ip_mmap"
#    --> Write to registers:   self.ip_mmap['base_address'].set_u32(reg_addr, reg_data)
#    --> Read from registers:  reg_data = self.ip_mmap['base_address'].get_u32(reg_addra)
#
#  Create a dictionary "self.core" to obtain the physical address with the key 'core-name'
#    --> physical_address = self.core['core-name']
#
from regBlockEMU import RegBlock  # physical access to memory 
class Mem():
    def __init__(self):

        path_ip = os.getcwd()+ '/ip_cores.txt'    # file containing the IP-settings
        self.ip_list = []
        try:
            self.ip_settings = eval(open(path_ip, 'r').read())  
            print('Available IP:',self.ip_settings)
            for i,key in enumerate(self.ip_settings):
                self.ip_list.append(key)
        except:
            pass

        self.ip_mmap = dict()
        for item in self.ip_list:
            print('ip core at {:X}'.format(int(item,16)))
            self.ip_mmap[item]=(RegBlock(int(item,16),0x1000))
        print('ip mmap dictionary',self.ip_mmap)    

        # create dictionary with mapping 'core-name':address
        self.core = {}
        for key in self.ip_settings:
            name =self.ip_settings[key][0]
            self.core[name] = key
        print('core dictionary=',self.core)


class Slider():
    def __init__(self,regs,shadow_regs,reg_addr= 0,reg_slice = (0,3), slider_number = -1):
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
    def __init__(self,regs,shadow_regs,reg_addr = 0,reg_slice = (0,3), button_number = -1):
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
    def __init__(self,regs,shadow_regs,reg_addr = 0):
        self.regAddr        = reg_addr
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
    def __init__(self,regs,shadow_regs,reg_addr = 0,reg_slice = (0,3)):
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
    def __init__(self,regs,shadow_regs,reg_addr = 0,bcd_mode = False):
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

class Mic():    
    def __init__(self,regs,shadow_regs,mic_reg_addr = 0, dsp_reg_addr = 0):
        self.mic_addr       = mic_reg_addr
        self.dsp_addr       = dsp_reg_addr
        self.shadow_regs    = shadow_regs
        self.regs           = regs
        self.set_mode(True) # select mic as audio input
    
    def set_mode(self,audio_in_mode):
        # turn on either mic or line in
        mask = 0x60           # mask line_select and mic_select to zero
        self.shadow_regs[self.mic_addr]  &= ~mask
        if audio_in_mode:       # mic selected
            self.shadow_regs[self.mic_addr] |= 0x40
        else:                   # line in selected
            self.shadow_regs[self.mic_addr] |= 0x20
        self.regs.set_u32(self.mic_addr,self.shadow_regs[self.mic_addr])
                           
    def get(self):
        # get data from dsp_envelope
        return self.regs.get_u32(self.dsp_addr+1)
        
