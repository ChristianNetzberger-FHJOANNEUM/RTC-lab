# -*- coding: utf-8 -*-
"""
Created on Tue Feb 15 08:40:09 2022

@author: Net
$list 117
$comment Import Python modules
"""

# Example for Python import: import another Python file 'fruit_module.py'
import fruit_module
# instantiate an object of imported class "Fruit! and print its attributes
example_fruit1 = fruit_module.Fruit('orange',1.0,2)
print('My first example fruit = ',example_fruit1.__dict__)

# Example: import a specific class from a Python file
from fruit_module import Fruit    
# instantiate an object of imported class "Fruit! and print its attributes
example_fruit2 = Fruit('orange',1.0,2)
print('My second example fruit = ',example_fruit2.__dict__.keys())

print('\n-----------------------\n') # spacer lines

# seasonal prices in €/kg
seasonal_prices = {'apple': 2.9,'orange':3.9,'banana':2.0,'melon': 2.5}

# create empty shopping list
shopping_list = []

# now let's go shopping.........
shopping_list.append(Fruit('banana',0.2,10))   # 10 bananas with 0.2kg each
shopping_list.append(Fruit('apple',0.3,14))    # 14 apples with 0.2kg each
shopping_list.append(Fruit('melon',2.5,4))     # 3 melons with  2.5kg each

print('Our shopping list contents: ', shopping_list)    # the list contains Fruit objects
print('\nAll fruits we shopped:-------')
for item in shopping_list:
    print(item.number_of_fruits, item.fruit_type)
# what we shopped:
    
"""
An iterable is any Python object capable of returning its members one at a time, 
permitting it to be iterated over in a for-loop. 
Familiar examples of iterables include lists, tuples, and strings 
- any such sequence can be iterated over in a for-loop
"""    
# get total weight of all fruits
weight = 0
for item in shopping_list:
    weight += item.get_weight()
print('\nTotal weight of fruit purchase is: {} kg'.format(weight))    

# get total cost of our purchase
cost = 0
for item in shopping_list:
    cost += item.get_price(seasonal_prices)
print('Total cost of fruit purchase is: {} €'.format(cost))    
    
import time
while True:
    time.sleep(1)
#     
        
        
