# -*- coding: utf-8 -*-
"""
Created on Mon Feb  7 10:31:29 2022 

@author: Net
$list 25
$comment Simple math with Python
"""

# Data Types and printing
value_1 = 45
print('value_1 = ',value_1, 'type=',type(value_1))

value_2 = 2
print('value_2 = ',value_2, 'type=',type(value_2))

value_3 = 4.2
print('value_3 = ',value_3, 'type=',type(value_3))

quotient = value_1 / value_2
print('\nvalue_1 / value_2 = ',quotient, type(quotient))

integer_quotient = value_1 // value_2
print('\nvalue_1 // value_2 = ',integer_quotient, type(integer_quotient))

sum_1 = value_1 + value_3
print('\nvalue_1 + value_2 =:',sum_1,'type=',type(sum_1))

int_value_3 = int(value_3)
print('\ntype conversion to integer: ',value_3,'-->',int_value_3)

float_value_2 = float(value_2)
print('\ntype conversion to float: ',value_2,'-->',float_value_2)

some_string = '123'
some_int = int(some_string)
print('\nstring converted to integer:', some_int,'type=',type(some_int))

some_string = '3E8'
some_int = int(some_string,16)
print('\nhexstring converted to integer:', some_int,'type=',type(some_int))

some_string = '65.21'
some_float = float(some_string)
print('\nstring converted to float:', some_float,'type=',type(some_float))

# -- no limitation to integer word size:
big_number = 123456789011223344556677889900
print('\nbig number = ',big_number,'type=',type(big_number))

# conversion to string
some_string = str(big_number)
print('\ninteger converted to string:',some_string,'type=',type(some_string))

# infinite loop to keep external terminal open, press CTRL-C to terminate
while True:
    pass