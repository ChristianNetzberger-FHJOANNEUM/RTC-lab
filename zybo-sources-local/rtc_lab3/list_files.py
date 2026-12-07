# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021

@author: Net
$list 3000
$comment  List Python Scripts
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
print('\nPython scripts with comment string:-----------------')
c_list = []
for file in file_list:
    with open(file,'r') as f:
        found = False
        for line in f:
            if '$comment' in line:  #'$comment' might appear in several lines!
                found = True
                position = line.find('$comment')     # find the position of the search string
                comment = line[position+8:].strip()  # strip newline char from line
        if found:
            c_list.append([file,comment])

for item in c_list:
    print(item[0],item[1])

print('\n---- Python scripts with list index:--------------------------------------------------------')
# check whether the string '$list' is included in a file
l_list = []
for file in file_list:
    with open(file,'r') as f:
        cfound = False
        lfound = False
        for line in f:
            if not cfound:
                if '$comment' in line:  #'$comment' might appear in several lines!
                    cfound = True
                    position = line.find('$comment')     # find the position of the search string
                    comment = line[position+8:].strip()  # strip newline char from line
            if not lfound:
                if '$list' in line:  #'$comment' might appear in several lines!
                    lfound = True
                    position = line.find('$line')     # find the position of the search string
                    index = line[position+6:].strip()  # strip newline char from line
                    #print(line)
                    index = int(index)  # convert string into integer
        if lfound:
            l_list.append([file,index,comment])
           
l_list = sorted(l_list, key = lambda x: x[1]) # sort list according to second element (has index 1)
for item in l_list:
    print('{:<25}\t{}\t{}'.format(item[0],item[1],item[2]))

if False:
    cnt = 0
    for i,item in enumerate(l_list):
        if item[1] > 110:
            cmd = 'copy {} lab3{}zybo_lab3_{:d}.py'.format(item[0],os.path.sep,cnt)
            cnt += 1
            print(cmd)
            os.system(cmd)
    
    
    
#===========================================================================
#  TODO:
#     change the code such that only the first occurrence of $comment is found!
#     because this fails for particularly THIS python script
#    
while True:
    time.sleep(1)
    
    