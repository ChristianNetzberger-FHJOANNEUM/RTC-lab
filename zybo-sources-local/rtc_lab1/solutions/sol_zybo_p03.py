# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 18:59:55 2021

@author: Net
$list 60
$comment  List operations

"""
import time

list1 = []  # create empty list
print('type=',type(list1), 'content=',list1)

list2 = [0]  # create list
print('type=',type(list2), 'content=',list2)

list3 = [0]*6  # create list
print('type=',type(list3), 'content=',list3)

list3.append('a') # append element to list
list3.append('b') # append element to list
print('type=',type(list3), 'content=',list3)

# this is a list comprehension -------------------------
list4 = [i for i in range(8)]
print('type=',type(list4), 'content=',list4)

list4 = [i*i+1 for i in range(8)]
print('type=',type(list4), 'content=',list4)


for item in list4:
    print(item)  

for item in list4:
    print(item,end=',')  
print('\n')

for i,item in enumerate(list3):
    print('{:4d}\t{}'.format(i,item))  

#==============================================================================
#
#  TODO:  create a list of 10 elements, containing odd numbers in ascending order, 
#         starting from 4, and print the list

list5 = [2*i+4 for i in range(10)]
print('\n List with 10 odd numbers, starting from 4: ',list5)

while True:
    time.sleep(1)