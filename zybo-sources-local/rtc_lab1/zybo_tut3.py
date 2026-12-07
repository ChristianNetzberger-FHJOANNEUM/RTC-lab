# -*- coding: utf-8 -*-
"""
Created on Mon Feb  7 11:45:53 2022

@author: Net
$list 30
$comment Example code for list operations
"""
import sys
print('Python version=',sys.version)
print('Version info  =',sys.version_info)
print('------------------------------------\n')

#-------------- Python LISTs --------------------------
my_list = ['car','radio','chicken']
print(my_list, type(my_list))

another_list = [1,'text',3.14,my_list]

# ---- FOR LOOP ---------------------------------------
print('---my_list:----------- ')
for item in my_list:
    print(item)
    
print('\n---another_list:----------- ')
for item in another_list:
    print(item)

print('\n----append item to list:-------')    
my_list.append(1000)
print(my_list)    
print('length of "my_list" is:',len(my_list))

print('\n----pop first item from list:-------')    
my_list.pop(0)
print(my_list)    
print('length of "my_list" is:',len(my_list))

print('\n----pop last item from list:-------')    
my_list.pop()
print(my_list)    
print('length of "my_list" is:',len(my_list))

print('\n----insert item into list:-------')    
my_list.insert(1,'animal')
print(my_list)    
print('length of "my_list" is:',len(my_list))

##---- enumeration --------------------------
print('\n----enumeration of list items:-----------')
for n,item in enumerate(another_list):
    print(n,item)

#---- add lists ------------
print('\nadd to lists:------------------------------------------')
new_list = my_list + another_list
print('new_list',new_list)

#--boolean types---------------
print('\n-------- Boolean data type------------------')
my_bool_value = True
your_bool_value = False
print('Boolean value:',my_bool_value,'type=',type(my_bool_value))

other_value = not my_bool_value
print('Boolean value:',other_value,'type=',type(other_value))

if my_bool_value:
    print('my_bool_value is True')
    
if not your_bool_value:
    print('Wow, your_bool_value is False!')

#--infinite loop to keep the external terminal open---
print('\npress CTRL-C to terminate')

import time
while True:
    time.sleep(1) # sleep for 1sec