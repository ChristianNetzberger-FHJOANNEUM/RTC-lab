# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021

@author: Net
$list 40
$comment  Get Current Working Directory and list of files
"""
import time,os

wdir = os.getcwd()
print('Current Working Directory:',wdir)

# function is modified to consider '.*' extension !!!
def list_scripts(extension):
    file_list = []
    for file in os.listdir("."):
        if extension == '.*':           # extra code
             file_list.append(file)     # extra code
        else:                           # extra code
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
#  TODO: print out also all files and the number of all files
#        inside our current working diretora     

all_files = list_scripts('.*')
print('\n---- ALL files in our working directory:--------')
print(all_files)
print('\nNumber of all files = ',len(all_files))

while True:
    time.sleep(1)