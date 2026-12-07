# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021

@author: Net
$list 100
$comment  Light Barrier - Read from FIFO
"""
import time
from regBlockEMU import RegBlock
from peripherals import Display

class SpeedTrap():
    def __init__(self,light_barrier1_pin,light_barrier2_pin,guardtime):
        self.mux1 = light_barrier1_pin
        self.mux2 = light_barrier2_pin
        self.guardtime = guardtime
        self._config()

    #-- configure the HW speedtrap ------------------   
    def _config(self):   
        speed_trap_en = 1
        ctrl_val = self.mux1 + (self.mux2 << 4) + (speed_trap_en << 8) + (self.guardtime << 16)
        # reset the FIFO
        ip['core'].set_u32(light_barrier_addr,0)
        # configure the GPIO-pins and guardtime, enable the FIFO, 
        ip['core'].set_u32(light_barrier_addr,ctrl_val)

    #-- read timestamps from FIFO -------------------    
    def get(self):
        fifosize = ip['core'].get_u32(fifo_rd_size_addr)
        timestamp = []
        phase = []
        for i in range(fifosize):
            ts = ip['core'].get_u32(fifo_addr)
            ph = (ts & 0xC0000000) >> 30 # get sequence number
            ts  &= 0x3FFFFFFF  # mask sequence number
            timestamp.append(ts)
            phase.append(ph)
    
        print('HW fifosize=',fifosize)
        print('HW timestamps:',timestamp,phase)   
        deltatime1 = deltatime2 = 0
        if fifosize >= 4:
            light_barrier1_hit = (timestamp[1] - timestamp[0]) // 100000    
            light_barrier2_hit = (timestamp[3] - timestamp[2]) // 100000
            deltatime1 = (timestamp[2] + timestamp[3] - timestamp[0] - timestamp[1]) / 200   # usec
            deltatime2 = (timestamp[2] -  timestamp[0] ) /100   # usec
            print('lb1 hit = {}ms  lb2 hit = {}ms  deltatime1 = {:.3f}ms  deltatime2 = {:.3f}ms'.format(light_barrier1_hit,light_barrier2_hit,deltatime1/1000,deltatime2/1000)) 
        return deltatime1, deltatime2
    
    
fifo_addr          = 0x6
fifo_rd_size_addr  = 0x8
display_addr       = 0x1A
gpio_input_addr    = 0x16
light_barrier_addr = 0x17
light_barrier1_pin = 7
light_barrier2_pin = 3
guardtime          = 1000 # 1msec
shadow_regs        = [0]*32

# create memory mappings for the 2 ip-cores
ip = dict()
ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
        
# -- TO BE DONE:  SPEED TRAP Software Implementation -------------------
def sw_speed_trap():
          
    return 1  # dummy return value, replace with measured deltatime

            
display  = Display(ip['core'],shadow_regs,display_addr,True)

hw_speed_trap = SpeedTrap(light_barrier1_pin,light_barrier2_pin,guardtime)

#  ASSUMED lightbarrier distance
distance = 0.1

while True:
    print('\n=================================================')
    deltatime = sw_speed_trap()
    velocity = distance / deltatime
    print('Delta Time = {:.3f} s   Speed = {:.3f}m/s'.format(deltatime,velocity))
    display.set((int(velocity*1000)))
    hw_speed_trap.get()

    time.sleep(0.01)