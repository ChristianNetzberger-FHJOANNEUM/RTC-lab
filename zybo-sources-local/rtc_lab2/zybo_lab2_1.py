# -*- coding: utf-8 -*-
"""
Created on Thu Mar 10 23:23:31 2022

@author: Net
$list 2010
$comment Access the Leds

"""

from regBlockEMU import RegBlock  

ipcore_addr  = 0x83C10000     # IP core base address
led_addr = 0x01               # address offset for the leds

# -- create a memory mapping  of 4KB size (0x1000 bytes) --------
ip_core = RegBlock(ipcore_addr,0x1000,'D:\\mem.bin')
    
# --- infinite loop  to input values ------------
while True:
    led_value = input('Enter hexadecimal value for LEDs:')
    led_intval = int(led_value,16)

    ip_core.set_u32(led_addr,led_intval)
