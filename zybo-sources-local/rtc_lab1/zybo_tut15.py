# -*- coding: utf-8 -*-
"""
Created on Tue Feb 15 08:40:09 2022

@author: Net
$list 115
$comment Example for Class and object instantiation
"""

class Fruit():
    # --- constructor -------
    # 'self' references the instantiated object itself! it is the own address of this object
    def __init__(self,fruit_type,fruit_size,number_of_fruits):
        #--- class attributes ----
        self.fruit_type       = fruit_type
        self.fruit_size       = fruit_size
        self.number_of_fruits = number_of_fruits
    
    # --- class method ---
    def get_price(self, seasonal_prices):
        seasonal_value = seasonal_prices[self.fruit_type]
        total_price = self.fruit_size*self.number_of_fruits*seasonal_value
        return total_price
    
    # --- class method ---
    def get_weight(self):
        total_weight = self.fruit_size*self.number_of_fruits
        return total_weight
    
# we go shopping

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
        
        
