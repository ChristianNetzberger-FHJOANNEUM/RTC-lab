# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021 

@author: Net
$list 150
$comment Determine min/max/average times to access pmod pins
"""
import time
from regBlockEMU import RegBlock 

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
profiler_addr = 0x200
ip = dict()

# create memory mappings for the 2 ip-cores
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
    
def profiler(n):
    return ip['bridge'].get_u32(profiler_addr+n)        

#===================================================
#  TODO: 1) for 1000 write operations to the pmod, determine min, max and average times
#        2) print the results
#
pmod_addr = # ????? get pmod_o address from register table
cnt = 0
while True:
    profiler(0)                        # dummy read from profiler register
    ip['core'].set_u32(pmod_addr,cnt)  # write couter value to PMOD
    deltatime = profiler(0)            # time difference since dummy read
    cnt += 1
    if (cnt % 1000) == 0:
        print(deltatime)
    time.sleep(0.001)