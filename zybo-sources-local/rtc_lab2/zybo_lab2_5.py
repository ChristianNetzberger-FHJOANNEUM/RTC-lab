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
   # TO BE DONE
   pass


def start_sensor():
   # TO BE DONE
   pass
    
def set_display(val):
    # TO BE DONE
    pass

def decode_cmd(tab_entry):
    # TO BE DONE
    pass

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