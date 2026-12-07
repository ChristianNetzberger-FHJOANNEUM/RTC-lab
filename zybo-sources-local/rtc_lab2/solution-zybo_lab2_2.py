# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 2020
$comment Get HWID and msec-timestamp from dma-bridge
"""
# -- import the RegBlock class with Windows emulation ---
from regBlockEMU import RegBlock  

#register addresses
led_addr       = 0x01
hwid_addr      = 0x00
timestamp_addr = 0x01

# --- dictionary for address definitions----
ip_dict = {'bridge': 0x43C00000, 'core':0x83C10000}

# -- create a dictionary of memory mappings --------
ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))

# get the hardware id
hwid = ip['bridge'].get_u32(hwid_addr)
print('Hardware-ID = {:08X}'.format(hwid))

# get the msec-timestamp from the dma-bridge
t_msec = ip['bridge'].get_u32(timestamp_addr)
t_sec = t_msec/1000
print('\nTimestamp in msec:', t_msec)
print('Timestamp in  sec:',t_sec)

# compute timestamp in integer seconds
ts = t_msec // 1000   # integer division!
print('\nTimestamp in Seconds:',ts)
print('Timestamp modulo 16:',ts & 0xF)

# write value to the LEDs
ip['core'].set_u32(led_addr,ts)

display_addr = 0x1A
while True:
    t_msec = ip['bridge'].get_u32(timestamp_addr)
    ts = t_msec // 1000   # integer division!
    ip['core'].set_u32(led_addr,ts)
    ip['core'].set_u32(display_addr,ts)
    
