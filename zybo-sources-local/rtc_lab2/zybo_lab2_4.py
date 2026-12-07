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


 
    
    
    
