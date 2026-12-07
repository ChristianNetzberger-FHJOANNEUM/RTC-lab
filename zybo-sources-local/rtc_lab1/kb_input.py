# -*- coding: utf-8 -*-
"""
Created on Mon Mar  2 11:27:37 2020

@author: Net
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
