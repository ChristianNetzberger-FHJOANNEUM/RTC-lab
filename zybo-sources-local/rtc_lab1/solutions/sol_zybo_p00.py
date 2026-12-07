# -*- coding: utf-8 -*-
"""
Created on Mon Mar  8 21:08:32 2021  

@author: Net
$list 10
$comment Platform and OS Information 

"""
import os,sys,platform

print('----PLATFORM and OS Information:--------\n'); 
print('sys.platform:         ',sys.platform);
print('platform.architecture:',platform.architecture()) 
print('platform.processor:   ',platform.processor())
print('platform.machine:     ',platform.machine())
print('os.name:              ',os.name)
 
#================================================
# TODO:  
#    1)  add code to print the following messages:
#        if the script runs on the ZYBO, print 'Script runs on ZYBO'
#        if the script runs on the PC, print 'Script runs on PC' 
#    2   print out the data type of sys.platform()
#    3)  print out the data type of platform.architecture())
#    4)  What is the difference between platform.architecture and platform.architecture() ?
#        Determine both data types!

if sys.platform == 'win32':
    print('Script runs on PC')
else:
    print('Script runs on ZYBO')

print('Data type of *sys.platform" is: ',type(sys.platform))
print('Data type of *platform.architecture()" is: ',type(platform.architecture()))
print('Data type of *platform.architecture" is: ',type(platform.architecture))

#--infinite loop to keep the external terminal open---
print('press CTRL-C to terminate')
while True:
    pass