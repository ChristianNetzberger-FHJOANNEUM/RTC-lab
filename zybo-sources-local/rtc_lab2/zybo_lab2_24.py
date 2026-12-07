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
print('Non-blocking KB-Input: type ESC to exit...')
print("Valid commands: 'sli', 'but'")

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
            # TO BE DONE
            print('get buttons')
            pass
    
        if getSliders:
            # TO BE DONE
            print('get sliders')
            pass

        if setLeds:
            print('set leds')
            # TO BE DONE
            pass
