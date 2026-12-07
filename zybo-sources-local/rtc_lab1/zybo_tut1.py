# -*- coding: utf-8 -*-
"""
Created on Mon Feb  7 10:31:29 2022

@author: Net
$list 20
$comment Example code for data types and print function
"""

# Data Types and printing
value_1 = 100
print(value_1)

value_2 = 200
print(value_2, type(value_2))

sum_1 = value_1 + value_2
print('The data type of the sum is:',type(sum_1))
print('The sum of both values is:',sum_1)

value_3 = 20.2
print(value_3, type(value_3))

sum_2 = sum_1 + value_3
print('The data type of the sum is:',type(sum_2))
print('The sum of both values is:',sum_2)
print('\n')   # print a newline

#----- if statement ---------------------------------
if sum_1 > sum_2:
    print('sum_1 is greater than sum_2')
else:
    print('sum_1 is not greater than sum_2')
    
if value_1 > value_2:
    print('value_1 is greater than value_2')    
elif value_1 == value_2:
    print('value_1 is equal to value_2')
else:
    print('value_1 is less than value_2')    

#---- data type 'string' --------------
msg_1 = 'This is a message'
msg_2 = "This is another message"
msg_3 = 'Here is "msg_3"'
msg_4 = "There may be another 'msg_4' existing!"

""" 
This is a comment string
that occupies two lines!
"""
    

print(msg_1, type(msg_1))
print(msg_2, type(msg_2))
print(msg_3, type(msg_3))
print(msg_4, type(msg_4))

final_msg = msg_3 + msg_4
print('The final message is:',final_msg)

nicer_msg = msg_3 + ' --> ' + msg_4
print('This looks nicer:',nicer_msg)

# infinite loop to keep external terminal open, press CTRL-C to terminate
while True:
    pass