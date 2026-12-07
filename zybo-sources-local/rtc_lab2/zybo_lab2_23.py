# -*- coding: utf-8 -*-
"""
Created on Tue Mar  3 16:08:07 2020

@author: Net
$list 2230
$comment Non-blocking keyboard input using class KbHit() - serial console

"""
from kbHit import KBHit
# Test    
if __name__ == "__main__":

    kb = KBHit()

    print('Hit any key, or ESC to exit')

    while True:

        if kb.kbhit():
            c = kb.getch()
            if ord(c) == 27: # ESC
                break
            print(c)
