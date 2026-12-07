# -*- coding: utf-8 -*-
"""
Created on Tue Mar  3 15:50:30 2020

@author: Net
$list 2220
$comment Keyboard stdin 
"""

import sys,select

if __name__ == '__main__':  

    # welcome message
    print("WELCOME to the ZYBO world  ....press Ctrl+C to quit!")
    getButtons = 0
     
    while True:
        while sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
          line = sys.stdin.readline()          
          if line:
              if line.rstrip() == "but":      
                  getButtons = 1
          else: # an empty line means stdin has been closed
            print('exit...')
            exit(0)
      
        if getButtons: 
            getButtons=0
            print("read buttons")
