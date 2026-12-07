# -*- coding: utf-8 -*-
"""
Created on Sun Feb 13 15:26:41 2022

@author: Net
https://www.python-kurs.eu/threads.php
$list 2210
$comment Multi-Threading Light Sensor

"""

import time
from threading import Thread
from multiprocessing import  Queue

import time
from regBlockEMU import RegBlock
from peripherals import Button, Slider, Buzzer, Led, LuxMeter, Display

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
buzzer_addr   = 0x09
buzzer_slice  = (0,2)
slider_addr   = 0x00
slider_slice  = (4,7)
button_addr   = 0x00
button_slice  = (0,3)
led_addr      = 0x01
led_slice     = (0,3)
luxmeter_addr = 0x18
display_addr  = 0x1A

shadow_regs   = [0]*32

# create memory mappings for the 2 ip-cores
ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
  
buzzer   = Buzzer(ip['core'],shadow_regs,buzzer_addr,buzzer_slice)
sliders  = Slider(ip['core'],shadow_regs,slider_addr,slider_slice,-1)
leds     = Led(ip['core'],shadow_regs,led_addr,led_slice)
button0  = Button(ip['core'],shadow_regs,button_addr,button_slice,0)
display  = Display(ip['core'],shadow_regs,display_addr,True)
luxmeter = LuxMeter(ip['core'],shadow_regs,luxmeter_addr)
luxmeter.start()
buzzer.set_state(True)

# -----------Thread to read the light sensor ------------------------
def sensor(q):
    print ('Start sensor thread...')
    while True:
        time.sleep(0.1)
        lux = luxmeter.get()
        print('Luxmeter: {:5d} lx'.format(lux),end='\r')
        display.set(lux)
        q.put(lux)

q = Queue()

t = Thread(target=sensor, args=(q,))
t.start()

while True:
    if q.qsize():
        luxval = q.get()
        if luxval < 10:
            print('WARNING: less than 10 lx         ', end = '')
    time.sleep(0.1)


