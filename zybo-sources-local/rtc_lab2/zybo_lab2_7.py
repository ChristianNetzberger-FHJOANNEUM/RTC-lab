# -*- coding: utf-8 -*-
"""
Created on Thu Mar 11 23:20:19 2021

@author: Net
$list 2070
$comment  matplotlib demo - display image - X11 output on ZYBO
"""

import os
import matplotlib
if os.name == 'posix':
    matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from matplotlib import image
from matplotlib import pyplot as plt 

# load image as pixel array
image = image.imread('python_logo.png')
# summarize shape of the pixel array
print(image.dtype)
print(image.shape)
# display the array of pixels as an image

plt.imshow(image)
plt.show()

#=======================================================================
#
#  TODO:  add a function to plot the image, when a ZYBO button is pressed
#