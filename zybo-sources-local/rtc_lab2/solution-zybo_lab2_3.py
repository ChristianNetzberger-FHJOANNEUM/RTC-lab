# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 2030
$comment Access the Display - Binary to BCD encoder
"""
# -- import the RegBlock class with Windows emulation ---
from regBlockEMU import RegBlock  

#register addresses
led_addr       = 0x01
display_addr   = 0x1A
hwid_addr      = 0x00
timestamp_addr = 0x01

# --- dictionary for address definitions----
ip_dict = {'bridge': 0x43C00000, 'core':0x83C10000}

# -- create a dictionary of memory mappings --------
ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))

# Example value
binval = 100

#compute the bcd-code
bcd0 = binval % 10
binval = binval // 10
bcd1 = binval % 10
binval = binval // 10
bcd2 = binval % 10

bcd_code = bcd0 + bcd1*16 + bcd2 * 256
#alternately
bcd_code = bcd0 + (bcd1<<4) + (bcd2<<8)

print(bcd2,bcd1,bcd0)

#---display the value-----
display_addr = 0x1A
ip['core'].set_u32(display_addr,bcd_code)
 
binval = 100
bcd_code = 0
for i in range(8):
    decival = binval % 10
    decival = decival << (4*i)  # shift by 4*i positions = multiply by 16**i
    bcd_code += decival  
    binval //= 10

print(binval)

binval = 100 

def bin2bcd(binval):
    bcd_code = 0
    for i in range(8):
        decival = binval % 10
        decival = decival << (4*i)  # shift by 4*i positions = multiply by 16**i
        bcd_code += decival  
        binval //= 10
    return bcd_code   

bcd_code = bin2bcd(123)  
  
#---display the value-----
display_addr = 0x1A
ip['core'].set_u32(display_addr,bcd_code)

# solution -A-------------------------------------------
while True:
    val = input('Enter a number:')
    intval = int(val)
    bcd_code = bin2bcd(intval)  
    ip['core'].set_u32(display_addr,bcd_code)

# solution B-----------------------------------------------
while True:
    val = input('Enter a number:')
    hexval = int(val,16)
    ip['core'].set_u32(display_addr,hexval)
    
# solution -C -------------------------------------
def bin2bcd(binval):
    bcd_code = 0
    blank_mask = 0
    for i in range(8):
        decival = binval % 10
        if decival == 0:
            blank_mask = blank_mask | (1 << i)
        else:
            blank_mask = 0
        decival = decival << (4*i)  # shift by 4*i positions = multiply by 16**i
        bcd_code += decival  
        binval //= 10
    return bcd_code,blank_mask   

while True:
    val = input('Enter a number:')
    intval = int(val)
    bcd_code, blank_mask = bin2bcd(intval)  
    ip['core'].set_u32(display_addr,bcd_code)
    blank_mask <<= 8  #blank is in reg0x1B slice 15:8
    print('blankmask = {:08X}'.format(blank_mask))
    ip['core'].set_u32(display_addr+1,blank_mask)

    
    
