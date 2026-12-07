# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 2050
$comment  Lux meter command table decoder
"""
import time
from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
sensor_addr    = 0x18
display_addr   = 0x1A
i2c_table_addr = 0x40

# create memory mappings for the 2 ip-cores
ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    

def get_i2c_table():
    table = []
    for i in range(0x40,0x50):
        value = ip['core'].get_u32(i)
        table.append(value)
    return table

def get_sensor():
    value = ip['core'].get_u32(sensor_addr)
    value &= 0xFFFF
    return value


def start_sensor():
    ip['core'].set_u32(sensor_addr,1)
    
def set_display(val):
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

    bcd, blankmask = bin2bcd(val)

    ip['core'].set_u32(display_addr+1,blankmask << 8)
        
    ip['core'].set_u32(display_addr,bcd)
    

def decode_cmd(tab_entry):
    opcode = (tab_entry >> 20) & 0x7F
    #print(opcode,opcodes[opcode])
    slv_addr  = 0
    wait_time = 0
    jmp_disp  = 0
    if opcodes[opcode] in ['WRITE','READ','WRITE/READ']:
        slv_addr = (tab_entry >> 8) & 0x7F
    elif opcodes[opcode] == 'WAIT':
        wait_time = tab_entry & 0xFFFFF
    elif opcodes[opcode] == 'JUMP':
        jmp_disp = tab_entry & 0xFFFFF
    return opcodes[opcode], slv_addr, wait_time, jmp_disp

start_sensor()
i2c_table = get_i2c_table()
opcodes = {0:'NOP',1:'WRITE', 2:'READ', 3:'WRITE/READ', 4:'WAIT', 5:'JUMP'}

for i,item in enumerate(i2c_table):
    opcode,slv_addr, wait_time,jmp_disp = decode_cmd(item)
    if opcode in ['WRITE','READ','WRITE/READ']:
        print('TAB_{:02d} = {:08X}  opcode={:<20} slv_addr=0x{:X}'.format(i,item,opcode,slv_addr))
    elif opcode in ['WAIT']:
        print('TAB_{:02d} = {:08X}  opcode={:<20} wait for {}msec'.format(i,item,opcode,wait_time/1000))
    elif opcode in ['JUMP']:
        print('TAB_{:02d} = {:08X}  opcode={:<20} jump back {}'.format(i,item,opcode,jmp_disp))

    

while True:
    lux = get_sensor()   
    set_display(lux)
    print('Luxmeter: {:5d} lx'.format(lux),end='\r')
    time.sleep(0.2)