# -*- coding: utf-8 -*-
"""
Created on Tue Mar 17 21:09:59 2020

@author: Net
"""

import os
    
def list_all_scripts():  
    file_list = []
    dir_list  = []
    dir_path  = os.path.dirname(os.path.realpath(__file__))
    
    for root, dirs, files in os.walk("."):
        for directory in dirs:
            dir_list.append(os.path.join(root,directory))
        for file in files:
            if file.endswith(".py") and file != 'run.py':
                 docstring=''
                 try:
                     with open(file,'r') as f:
                         for line  in f:
                             try:
                                 if '$' in line:
                                     line=line.lstrip('#')
                                     line=line.replace('$',' ')
                                     line=line.lstrip()
                                     line=line.rstrip()
                                     docstring = line
                             except:
                                 print('ERROR detected in line',line)
                 except:
                     print('ERROR in file',file,'line',line)
                 file_list.append([root, file.ljust(24, ' '),docstring])

    print('Available Python Scripts in {}: -----------------'.format(dir_path))
    for i in range(len(file_list)):
         print('{:4d}\t{} \t{}'.format(i,file_list[i][1],file_list[i][2]))  
    return file_list

def list_scripts():
    file_list = []
    for file in os.listdir("."):
        if file.endswith(".py"):
             file_list.append(file)
    
    for i,file in enumerate(file_list):
        print('{:4d}\t{}'.format(i,file))  
    return file_list

# get current work directory
dir_path = os.path.dirname(os.path.realpath(__file__))
#print(os.spawnl(os.P_DETACH, "C:\\Programme\\Notepad++\\notepad++",'test.txt'))
file_list = list_all_scripts()
while True:
    print("Type 'a' to list all Python scripts")
    nr = input('run script #')
    if nr == 'l':
        list_scripts()
    elif nr == 'a':
        list_all_scripts()
    else:
        try:
            index= int(nr)
            print(file_list[index])
            os.chdir(file_list[index][0])
            print('current directory is',os.getcwd(),file_list[index][1])
            # you may open the Python script in an editor
            # modify the path to the editor to your needs
            #1 launch notepad++
            #print('spawn return val = ',os.spawnl(os.P_DETACH, "C:\\Programme\\Notepad++\\notepad++.exe",file_list[index][1]))
            #2 launch Visual Studio Code
            print('VSC spawn return val = ',os.spawnl(os.P_DETACH,"E:\\Anaconda3\\Scripts\spyder.exe",'.',file_list[index][1]) )
            os.system('python '+file_list[index][1]) 
            os.chdir(dir_path)
        except:
            print("Invalid Number or Path")
                
    pass
