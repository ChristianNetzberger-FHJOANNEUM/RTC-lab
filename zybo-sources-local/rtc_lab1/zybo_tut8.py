# -*- coding: utf-8 -*-
"""
Created on Tue Mar  9 17:45:39 2021 

@author: Net
$list 70
$comment  Demonstration of List operations append,pop, sorting
"""
import time

list1 = ['a','z',True,False]  # create empty list
list2 = [0,1,2,3.14159265]  # create list
print('Sum of 2 lists:',list1+list2)

list3 = [1,2,3]*3
print('\nList multiple:',list3)

list4 = []
for i in range(10):
    list4.append(i*i)
print('\nAppending values to empty list:',list4)    

element = list4.pop()
print('\nPop last element from list:',element,'Remaining List:',list4)    

list5 = ['toast','butter','honey']
list6 = sorted(list5)
list7 = sorted(list5,reverse = True)
print('\n',list5,list6,list7)

#==================================================================================
#  TODO:  create a list with the following strings:  'raw' , 'well-done' , 'medium'
#
#         1) create sorted lists in ascending and descending order and print the lists
#         2) pop the first element from the list and append 'burnt' at the end - print the result
#         3) again, sort in ascending and descending order and print 
while True:
    time.sleep(1)