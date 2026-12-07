# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 1
$comment  Morse transmitter - Write to FIFO
"""
import time

from regBlockEMU import RegBlock

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200
buzzer_addr   = 0x9
fifo_addr     = 0x6

#--- MORSE ALPHABET ---------
ip = dict()

morsecode = {}
morsecode['A'] = '.-' 
morsecode['B'] = '-...' 
morsecode['C'] = '-.-.' 
morsecode['D'] = '-..' 
morsecode['E'] = '.' 
morsecode['F'] = '..-.' 
morsecode['G'] = '--.' 
morsecode['H'] = '....' 
morsecode['I'] = '..' 
morsecode['J'] = '.---' 
morsecode['K'] = '-.-' 
morsecode['L'] = '.-..' 
morsecode['M'] = '--' 
morsecode['N'] = '-.' 
morsecode['O'] = '---' 
morsecode['P'] = '.--.' 
morsecode['Q'] = '--.-' 
morsecode['R'] = '.-.' 
morsecode['S'] = '...' 
morsecode['T'] = '-' 
morsecode['U'] = '..-' 
morsecode['V'] = '...-' 
morsecode['W'] = '.--' 
morsecode['X'] = '-..-' 
morsecode['Y'] = '-.--' 
morsecode['Z'] = '--..' 

#---------------------------------------------
# TODO add Morse Codes for numbers 0 - 9

# --- Morse Encoder --------------------------
def encode(char):
    if char not in morsecode:
        print('ERROR:',char)
        return 0
    if char == ' ': # whitespace causes a break
        code = 0x04000000;
        return code
    code = 0
    for c in morsecode[char]:
        if c == '.':
            code += 2
        else:
            code += 3
        code <<= 2
    shift = (7 - len(morsecode[char]))*2 # left adjust the code to 16-bit
    #print('{:04X}'.format(code) ,shift   )
    code <<= shift
    #print('{:04X}'.format(code) ,shift   )
    code += 0x03000000
    return code

def set_speed(val):
    # TODO: add code for set_speed()
    return 0
            
def set_frequency(val):
    # TODO: add code for set_frequency()
    return 0

# create memory mappings for the 2 ip-cores
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    

def write_fifo(val):
    ip['core'].set_u32(fifo_addr,val)
    
def set_buzzer_mux(val):
    ip['core'].set_u32(buzzer_addr,val)
     

# set buzzer multiplexer to 'Morse'
set_buzzer_mux(0x2)

# transmit welcome message
write_fifo(encode('A'))
write_fifo(encode('B'))
write_fifo(encode('C'))

print('\n--- MORSE ENCODER ----------------------------')
print('Enter "$f" to set buzzer frequency in Hz' )
print('Enter "$s" to set speed timetick in msec\n' )
while True:
    msg = input('Enter Message:')   
    msg = msg.upper()    # convert string to uppercase letters
    tokens = msg.split() # split string into single tokens
    if tokens[0] == '$S':
        write_fifo(set_speed(tokens[1]))
    elif tokens[0] == '$F':
        write_fifo(set_frequency(tokens[1]))
    else:
        for c in msg:  
            write_fifo(encode(c))
        
    time.sleep(0.1)