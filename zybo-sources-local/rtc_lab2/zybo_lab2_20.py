# -*- coding: utf-8 -*-
"""
Created on Sun Feb 13 15:26:41 2022

@author: Net
https://www.python-kurs.eu/threads.php
$list 2200
$comment Multi-Threading Example

"""

import time
from threading import Thread

def sleeper(i):
    print ("thread %d sleeps for 5 seconds" % i)
    time.sleep(5)
    print( "thread %d woke up" % i)

for i in range(10):
    t = Thread(target=sleeper, args=(i,))
    t.start()
