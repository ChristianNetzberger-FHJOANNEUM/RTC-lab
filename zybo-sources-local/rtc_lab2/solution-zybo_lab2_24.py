# -*- coding: utf-8 -*-
"""
Created on Tue Mar  3 16:19:37 2020

@author: Net
$list 2240
$comment Non-blocking keyboard input - simple command processing

"""

from kbHit import KBHit

kb = KBHit()
getButtons=getSliders=0
setLeds = 0
print('Non-blocking KB-Input: type ESC to exit...')
print("Valid commands: 'sli', 'but', led")

from regBlockEMU import RegBlock
from peripherals import Button, Slider, Buzzer, Led, LuxMeter, Display

ip_dict = {'bridge': 0x43C00000, 'core': 0x83C10000}
slider_addr   = 0x00
slider_slice  = (4,7)
button_addr   = 0x00
button_slice  = (0,3)
led_addr      = 0x01
led_slice     = (0,3)

shadow_regs   = [0]*32

# create memory mappings for the 2 ip-cores
ip = dict()
for i,key in enumerate(ip_dict):
    ip[key] = RegBlock(ip_dict[key],0x1000,'D:\\mem{:d}.bin'.format(i))
  
sliders  = Slider(ip['core'],shadow_regs,slider_addr,slider_slice,-1)
leds     = Led(ip['core'],shadow_regs,led_addr,led_slice)
buttons  = Button(ip['core'],shadow_regs,button_addr,button_slice,-1)


while True:

    if kb.getline():
        if kb.escape:
            break
        #print(kb.line)
        tokens = kb.line.split()
        # the input string consists of an command and optional arguments
        cmd  = tokens[0]   # command string
        args = tokens[1:]  # command arguments

        if cmd == "but":      
            getButtons = 1
        if cmd == "sli":      
            getSliders = 1
        if cmd == "led":      
            setLeds = 1

        if getButtons:
            getButtons = 0
            val = buttons.get()
            print("get buttons: {:X}".format(val))
    
        if getSliders:
            getSliders = 0
            val = sliders.get()
            print("get sliders: {:X}".format(val))

        if setLeds:
            setLeds = 0
            ledval = int(args[0],16)# convert argument into hex number
            leds.set(ledval)
            print("set leds")
