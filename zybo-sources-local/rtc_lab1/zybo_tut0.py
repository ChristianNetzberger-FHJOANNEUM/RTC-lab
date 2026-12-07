# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021  

@author: Net
$list 10
$comment Platform and OS Information 

"""
import time,os,sys,platform

print('----PLATFORM and OS Information:--------\n'); 
print('sys.platform:         ',sys.platform);
print('platform.architecture:',platform.architecture()) 
print('platform.processor:   ',platform.processor())
print('platform.machine:     ',platform.machine())
print('os.name:              ',os.name)

#--- examples to print the type of a variable:
k = 100
print(type(k))  
foo = 3.1415
print(type(foo))
pwd = os.getcwd()
print(type(pwd),pwd)
print(type(os.getcwd))
  
#================================================
# TODO:  
#    1)  add code to print the following messages:
#        if the script runs on the ZYBO, print 'Script runs on ZYBO'
#        if the script runs on the PC, print 'Script runs on PC' 
#    2   print out the data type of sys.platform()
#    3)  print out the data type of platform.architecture())


#--infinite loop to keep the external terminal open---
print('press CTRL-C to terminate')
while True:
    time.sleep(1)