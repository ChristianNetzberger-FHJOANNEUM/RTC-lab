# -*- coding: utf-8 -*-
"""
Created on Mon Feb 21 13:44:09 2022

@author: Net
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
