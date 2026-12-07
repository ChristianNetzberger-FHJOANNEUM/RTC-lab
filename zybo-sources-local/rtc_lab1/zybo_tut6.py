# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021 

@author: Net
$list 50
$comment  Get Current Working Directory and sorted list of files
"""
import time,os

wdir = os.getcwd()
print('Current Working Directory:',wdir)

def list_scripts(extension):
    file_list = []
    for file in os.listdir("."):
        if file.endswith(extension):
             file_list.append(file)
    
    return file_list

py_files = list_scripts(".py")
no_of_files = len(py_files)

sorted_py_files = sorted(list_scripts(".py"),reverse = True) 
print('\n---------------------------------------')
print(py_files)
print('\n---------------------------------------')
print(sorted_py_files)
print('\n---------------------------------------')
 
#===========================================
#  TODO: print out also the number of all files
#        inside our current working directory     

while True:
    time.sleep(1)