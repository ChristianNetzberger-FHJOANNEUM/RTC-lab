# -*- coding: utf-8 -*-
"""
Created on Tue Feb 15 09:23:14 2022

@author: Net

$list 35
$comment String formatting demo

https://realpython.com/

https://realpython.com/python-f-strings/
"""

import sys
print('Python version=',sys.version)
print('Version info  =',sys.version_info)
print('------------------------------------')

my_list = ['car','radio','chicken']
print(my_list, type(my_list))

# str.format() ----------------------------------------------
for item in my_list:
    message = 'My list includes {} as an item'.format(item)
    print(message)
    
for n,item in enumerate(my_list):
    message = 'Item {:d} in my list is {}'.format(n,item)
    print(message)

print('\n') # print empty line as a vertical spacer

# f-string format  available for Python >= 3.6 ---------------
for item in my_list:
    message = f'My list includes {item} as an item' 
    print(message)
    
for n,item in enumerate(my_list):
    message = f'Item {n} in my list is {item}'
    print(message)

# format specifiers -----------------------------------------

value = 12345678

print('\n Format Specifiers:--------------------')
print('The value is {:d} in decimal'.format(value))
print('The value is {:X} in hexadecimal'.format(value))

print(f'The value is {value:d} in decimal')
print(f'The value is {value:X} in hexadecimal (uppercase letters')
print(f'The value is {value:x} in hexadecimal (lowercase letters')

   
import time
while True:
    time.sleep(1)    