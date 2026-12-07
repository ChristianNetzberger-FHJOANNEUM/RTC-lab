# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021

@author: Net
$list 90
$comment  Search for the $comment string
"""
import time,os

wdir = os.getcwd()
print('Current Working Directory:',wdir)

def list_scripts():
    file_list = []
    for file in os.listdir("."):
        if file.endswith(".py"):
             file_list.append(file)
    
    for i,file in enumerate(file_list):
        print('{:4d}\t{}'.format(i,file))  
    return file_list

file_list = list_scripts()

# check whether the string '$comment' is included in a file
c_list = []
for file in file_list:
    with open(file,'r') as f:
        found = False
        for line in f:
            if '$comment' in line and not found:     # MODIFICATION OF CODE is MADE H E R E !!!!
                found = True
                position = line.find('$comment')     # find the position of the search string
                comment = line[position+8:].strip()  # strip newline char from line
        if found:
            c_list.append([file,comment])

for item in c_list:
    print(item[0],item[1])
    
#===========================================================================
#  TODO:
#     change the code such that the first occurrence of $comment is found!
#     because this fails for particularly THIS python script
#    
while True:
    time.sleep(1)
    
    