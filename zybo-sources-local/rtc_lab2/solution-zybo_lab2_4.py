# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 2040
$comment Display the Lightsensor value
"""
# -- import the RegBlock class with Windows emulation ---
from regBlockEMU import RegBlock  

#register addresses
led_addr       = 0x01
display_addr   = 0x1A
hwid_addr      = 0x00
timestamp_addr = 0x01
luxmeter_addr  = 0x18

# --- dictionary for address definitions----
ip_dict = {'bridge': 0x43C00000, 'core':0x83C10000}

# -- create a dictionary of memory mappings --------
ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))

# solution ------------------------------------------------------------------------

def bin2bcd(binval):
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

ip['core'].set_u32(luxmeter_addr,1)  # trigger the sensor communication

while True:
    lux = ip['core'].get_u32(luxmeter_addr)
    print(lux)
    bcd_code, blank_mask = bin2bcd(lux)  
    ip['core'].set_u32(display_addr,bcd_code)
    blank_mask <<= 8  #blank is in reg0x1B slice 15:8
    ip['core'].set_u32(display_addr+1,blank_mask) # add blankmask and dp-mask
 
    
    
    
