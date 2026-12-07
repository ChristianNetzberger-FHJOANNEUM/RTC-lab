# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021

@author: Net
$list 80
$comment  Nested lists demo
"""
import time,os

wdir = os.getcwd()
print('Current Working Directory:',wdir)

def list_scripts():
    file_list = []
    for file in os.listdir("."):
        size = os.path.getsize(file)
        file_list.append([file,size])
    
    for i,file in enumerate(file_list):
        print('{:4d}\t{}\t{} bytes'.format(i,file[0],file[1]))  
    return file_list

result = list_scripts()

sorted_result = sorted(list_scripts(),reverse = True) 
print('\n---------------------------------------')
print(result)
print('\n---------------------------------------')
print(sorted_result)
print('\n---------------------------------------')
    
#====================================================================================
#  TODO: 1) from the result list, create a list which only contains the file sizes, 
#        2) sort this list in ascending order  and print it
#        3) compute and print the sum of all file sizes

print('\nList that contains only file sizes:------------------')
only_sizes = []
for item in result:  
    only_sizes.append(item[1])
print(only_sizes)

sorted_sizes = sorted(only_sizes)
print('\nsorted sizes:',sorted_sizes)

sum_of_sizes = 0
for item in sorted_sizes:
    sum_of_sizes += item
print('Sum of all file sizes:',sum_of_sizes)    
    
while True:
    time.sleep(1)
    
    