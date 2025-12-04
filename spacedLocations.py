# -*- coding: utf-8 -*-
"""
Created on Wed Dec  1 11:17:27 2021

@author: g515962
"""


import math
from numpy.random import random, randint, normal, shuffle, uniform
from numpy import sin, cos
import numpy as np
import matplotlib.pyplot as plt


allLocs  = []
allLocs.append([uniform(-0.3,.3),uniform(-0.3,.3)])

minDist = 0.1
numItems = 10

allx=[]
ally=[]
allx.append(allLocs[-1][0])
ally.append(allLocs[-1][1])


for countNum in range(numItems-1):
    keepGoing = True

    while keepGoing:
        allDists = []
        tooClose = []

        newX = uniform(-0.3,0.3)
        newY = uniform(-0.3,0.3)

        for item in range(len(allLocs)):
            
            dx = allLocs[item][0]-newX
            dy = allLocs[item][1]-newY
            
            allDists.append(math.sqrt(  dx**2 + dy**2 ))
            tooClose.append(allDists[-1]<=minDist)            

        if any(tooClose):
            keepGoing = True
        else:
            keepGoing = False
            allLocs.append([newX,newY])
            allx.append(newX)
            ally.append(newY)            
            
plt.scatter(allx, ally)
plt.show()
