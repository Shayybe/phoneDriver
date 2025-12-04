#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2021.2.3),
    on April 30, 2025, at 10:34
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

from __future__ import absolute_import, division

import psychopy
psychopy.useVersion('2021.2.3')


from psychopy import locale_setup
from psychopy import prefs
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors
from psychopy.constants import (NOT_STARTED, STARTED, PLAYING, PAUSED,
                                STOPPED, FINISHED, PRESSED, RELEASED, FOREVER)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard

stroopStimuli = [[ 'red',   'red',   'cong'], 
                 [ 'green', 'green', 'cong'], 
                 [ 'blue',  'blue',  'cong'], 
                 [ 'blue',  'green', 'incong'], 
                 [ 'red',   'blue',  'incong'],
                 [ 'green', 'red',   'incong']]
                 
stroopIntervals = [5, 5, 10, 10]

obSizes = [0.05, 0.05]
import math
from numpy.random import random, randint, normal, shuffle, uniform
from numpy import sin, cos
import copy

patterns    = ['black', 'collinear', 'orthogonal', 'checker', 'random']
blockSizes  = [40, 60]

stimImages = []

for currPat in patterns:
    for currBlockSize in blockSizes:
        pattName      = currPat + '_block' + str(currBlockSize) + '.png'
        pattNameRed   = currPat + '_block' + str(currBlockSize) + '_red' + '.png'
        pattNameGreen = currPat + '_block' + str(currBlockSize) + '_green' + '.png'
        
        stimImages.append(pattName)
        stimImages.append(pattNameRed)
        stimImages.append(pattNameGreen)

allStimNames = [];

resourceList = [
    {"name": "pracPatternNum", "path": "resources/pracPatternNum"},
    {'name': 'trialSteps.csv', 'path': 'resources/trialSteps.csv'},
    {'name': 'pracTrialSteps.csv', 'path': 'resources/pracTrialSteps.csv'},
    {'name': 'patternNum.csv', 'path': 'resources/patternNum.csv'},
    {'name': 'instructionsImage.png', 'path': 'resources/instructionsImage.png'},
    {'name': 'background.png', 'path': 'resources/background.png'},
    {'name': 'thankyouimage.png', 'path': 'resources/thankyouimage.png'},   
]



# append the randomly selected images to the resource list

for item in range(len(stimImages)):
    resourceList.append({'name': stimImages[item], 'path': 'resources/' + stimImages[item]})

#import sys
#def print_to_stderr(*a):
    # Here a is the array holding the objects
    # passed as the argument of the function
 #   print(*a, file = sys.stderr)
 
frameTolerance = 0.001  # how close to onset before 'same' frame
steerX = -0.30
steerY = -0.42
steerSz = 0.15

signX = -0.4
signY = 0.42

joyX = -0.30
joyY = -0.42
joyOpacity = 0
steerSection = steerSz/3

carX = 0#xlimMn+xlimMx
carY = -0.40
carWid = 0.05
carLen = 0.1

odometerStr = ""
odometerColour = 'green'
#import sys
#def print_to_stderr(*a):
    # Here a is the array holding the objects
    # passed as the argument of the function
 #   print(*a, file = sys.stderr)
 
frameTolerance = 0.001  # how close to onset before 'same' frame
steerX = -0.30
steerY = -0.42
steerSz = 0.15

signX = -0.4
signY = 0.42

joyX = -0.30
joyY = -0.42
joyOpacity = 0
steerSection = steerSz/3

carX = 0#xlimMn+xlimMx
carY = -0.40
carWid = 0.05
carLen = 0.1

odometerStr = ""
odometerColour = 'green'


# Ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
os.chdir(_thisDir)

# Store info about the experiment session
psychopyVersion = '2021.2.3'
expName = 'drivingStudy'  # from the Builder filename that created this script
expInfo = {'': ''}
expInfo['date'] = data.getDateStr()  # add a simple timestamp
expInfo['expName'] = expName
expInfo['psychopyVersion'] = psychopyVersion

# Data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
filename = _thisDir + os.sep + u'data/%s_%s' % (expName, expInfo['date'])

# An ExperimentHandler isn't essential but helps with data saving
thisExp = data.ExperimentHandler(name=expName, version='',
    extraInfo=expInfo, runtimeInfo=None,
    originPath='C:\\Dropbox\\psychopy\\phonedriver\\phoneDriver_lastrun.py',
    savePickle=True, saveWideText=True,
    dataFileName=filename)
logging.console.setLevel(logging.WARNING)  # this outputs to the screen, not a file

endExpNow = False  # flag for 'escape' or other condition => quit the exp
frameTolerance = 0.001  # how close to onset before 'same' frame

# Start Code - component code to be run after the window creation

# Setup the Window
win = visual.Window(
    size=[1000, 1000], fullscr=False, screen=0, 
    winType='pyglet', allowGUI=True, allowStencil=False,
    monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
    blendMode='avg', useFBO=True, 
    units='height')
# store frame rate of monitor if we can measure it
expInfo['frameRate'] = win.getActualFrameRate()
if expInfo['frameRate'] != None:
    frameDur = 1.0 / round(expInfo['frameRate'])
else:
    frameDur = 1.0 / 60.0  # could not measure, so guess

# Setup eyetracking
ioDevice = ioConfig = ioSession = ioServer = eyetracker = None

# create a default keyboard (e.g. to check for escape)
defaultKeyboard = keyboard.Keyboard()

# Initialize components for Routine "instructions"
instructionsClock = core.Clock()
instructionsImage = visual.ImageStim(
    win=win,
    name='instructionsImage', 
    image='instructionsImage.png', mask=None,
    ori=0.0, pos=(0, 0), size=(0.5, 0.5),
    color=[1,1,1], colorSpace='rgb', opacity=None,
    flipHoriz=False, flipVert=False,
    texRes=128.0, interpolate=True, depth=-1.0)

mouseClicks = event.Mouse(win=win)
mouseClicks.mouseClock = core.Clock()
mouseClicks.clicked_name = []

mouseClicks.tStart = None
mouseClicks.tStop = None
mouseClicks.tStartRefresh = None
mouseClicks.tStopRefresh = None
if hasattr(mouseClicks, 'status'):
    mouseClicks.status = NOT_STARTED

# Initialize components for Routine "preprac"
prepracClock = core.Clock()

# Initialize components for Routine "trialIntro"
trialIntroClock = core.Clock()
helpTextStrin = visual.TextStim(win=win, name='helpTextStrin',
    text='',
    font='Open Sans',
    pos=(0, 0), height=0.03, wrapWidth=0.7, ori=0.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=-1.0);
clickToBegin = visual.TextStim(win=win, name='clickToBegin',
    text='',
    font='Open Sans',
    pos=(0, -0.3), height=0.03, wrapWidth=None, ori=0.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=-2.0);

# Initialize components for Routine "trial"
trialClock = core.Clock()
steeringimage = visual.ImageStim(
    win=win,
    name='steeringimage', 
    image='drivingControl.png', mask=None,
    ori=0.0, pos=(steerX, steerY), size=(steerSz, steerSz),
    color=[1,1,1], colorSpace='rgb', opacity=None,
    flipHoriz=False, flipVert=False,
    texRes=128.0, interpolate=True, depth=-1.0)
carimage = visual.ImageStim(
    win=win,
    name='carimage', 
    image='car.png', mask=None,
    ori=0.0, pos=[0,0], size=1.0,
    color=[1,1,1], colorSpace='rgb', opacity=None,
    flipHoriz=False, flipVert=False,
    texRes=128.0, interpolate=True, depth=-2.0)
joyLocation = visual.ShapeStim(
    win=win, name='joyLocation',
    size=(0.01, 0.01), vertices='circle',
    ori=0.0, pos=[0,0],
    lineWidth=1.0,     colorSpace='rgb',  lineColor='red', fillColor='red',
    opacity=1.0, depth=-3.0, interpolate=True)
odometerText = visual.TextStim(win=win, name='odometerText',
    text='',
    font='Open Sans',
    pos=(-0.4, +0.35), height=0.04, wrapWidth=None, ori=0.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=-4.0);
redcircle = visual.ShapeStim(
    win=win, name='redcircle',
    size=(0.09, 0.09), vertices='circle',
    ori=0.0, pos=(signX, signY),
    lineWidth=1.0,     colorSpace='rgb',  lineColor='red', fillColor='red',
    opacity=None, depth=-5.0, interpolate=True)
whitecircle = visual.ShapeStim(
    win=win, name='whitecircle',
    size=(0.07, 0.07), vertices='circle',
    ori=0.0, pos=(signX, signY),
    lineWidth=1.0,     colorSpace='rgb',  lineColor='white', fillColor='white',
    opacity=None, depth=-6.0, interpolate=True)
speedlimittext = visual.TextStim(win=win, name='speedlimittext',
    text='',
    font='Open Sans',
    pos=[0,0], height=0.05, wrapWidth=None, ori=0.0, 
    color='black', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=-7.0);
phoneImage = visual.ImageStim(
    win=win,
    name='phoneImage', 
    image='phone.png', mask=None,
    ori=0.0, pos=[0,0], size=1.0,
    color=[1,1,1], colorSpace='rgb', opacity=None,
    flipHoriz=False, flipVert=False,
    texRes=128.0, interpolate=True, depth=-8.0)
yesRect = visual.Rect(
    win=win, name='yesRect',
    width=[1.0, 1.0][0], height=[1.0, 1.0][1],
    ori=0.0, pos=[0,0],
    lineWidth=1.0,     colorSpace='rgb',  lineColor='green', fillColor='green',
    opacity=None, depth=-9.0, interpolate=True)
noRect = visual.Rect(
    win=win, name='noRect',
    width=[1.0, 1.0][0], height=[1.0, 1.0][1],
    ori=0.0, pos=[0,0],
    lineWidth=1.0,     colorSpace='rgb',  lineColor='red', fillColor='red',
    opacity=None, depth=-10.0, interpolate=True)
dontknowRect = visual.Rect(
    win=win, name='dontknowRect',
    width=[1.0, 1.0][0], height=[1.0, 1.0][1],
    ori=0.0, pos=[0,0],
    lineWidth=1.0,     colorSpace='rgb',  lineColor='blue', fillColor='blue',
    opacity=None, depth=-11.0, interpolate=True)
stroopStringStim = visual.TextStim(win=win, name='stroopStringStim',
    text='',
    font='Open Sans',
    pos=[0,0], height=0.02, wrapWidth=None, ori=1.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=-12.0);

# Initialize components for Routine "premain"
premainClock = core.Clock()
mainStudytext = visual.TextStim(win=win, name='mainStudytext',
    text='We will now begin the main trials, your progress is now recorded.\n\n- Click Screen To Continue -',
    font='Open Sans',
    pos=(0, 0), height=0.04, wrapWidth=None, ori=0.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=-1.0);

# Initialize components for Routine "trialIntro"
trialIntroClock = core.Clock()
helpTextStrin = visual.TextStim(win=win, name='helpTextStrin',
    text='',
    font='Open Sans',
    pos=(0, 0), height=0.03, wrapWidth=0.7, ori=0.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=-1.0);
clickToBegin = visual.TextStim(win=win, name='clickToBegin',
    text='',
    font='Open Sans',
    pos=(0, -0.3), height=0.03, wrapWidth=None, ori=0.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=-2.0);

# Initialize components for Routine "trial"
trialClock = core.Clock()
steeringimage = visual.ImageStim(
    win=win,
    name='steeringimage', 
    image='drivingControl.png', mask=None,
    ori=0.0, pos=(steerX, steerY), size=(steerSz, steerSz),
    color=[1,1,1], colorSpace='rgb', opacity=None,
    flipHoriz=False, flipVert=False,
    texRes=128.0, interpolate=True, depth=-1.0)
carimage = visual.ImageStim(
    win=win,
    name='carimage', 
    image='car.png', mask=None,
    ori=0.0, pos=[0,0], size=1.0,
    color=[1,1,1], colorSpace='rgb', opacity=None,
    flipHoriz=False, flipVert=False,
    texRes=128.0, interpolate=True, depth=-2.0)
joyLocation = visual.ShapeStim(
    win=win, name='joyLocation',
    size=(0.01, 0.01), vertices='circle',
    ori=0.0, pos=[0,0],
    lineWidth=1.0,     colorSpace='rgb',  lineColor='red', fillColor='red',
    opacity=1.0, depth=-3.0, interpolate=True)
odometerText = visual.TextStim(win=win, name='odometerText',
    text='',
    font='Open Sans',
    pos=(-0.4, +0.35), height=0.04, wrapWidth=None, ori=0.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=-4.0);
redcircle = visual.ShapeStim(
    win=win, name='redcircle',
    size=(0.09, 0.09), vertices='circle',
    ori=0.0, pos=(signX, signY),
    lineWidth=1.0,     colorSpace='rgb',  lineColor='red', fillColor='red',
    opacity=None, depth=-5.0, interpolate=True)
whitecircle = visual.ShapeStim(
    win=win, name='whitecircle',
    size=(0.07, 0.07), vertices='circle',
    ori=0.0, pos=(signX, signY),
    lineWidth=1.0,     colorSpace='rgb',  lineColor='white', fillColor='white',
    opacity=None, depth=-6.0, interpolate=True)
speedlimittext = visual.TextStim(win=win, name='speedlimittext',
    text='',
    font='Open Sans',
    pos=[0,0], height=0.05, wrapWidth=None, ori=0.0, 
    color='black', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=-7.0);
phoneImage = visual.ImageStim(
    win=win,
    name='phoneImage', 
    image='phone.png', mask=None,
    ori=0.0, pos=[0,0], size=1.0,
    color=[1,1,1], colorSpace='rgb', opacity=None,
    flipHoriz=False, flipVert=False,
    texRes=128.0, interpolate=True, depth=-8.0)
yesRect = visual.Rect(
    win=win, name='yesRect',
    width=[1.0, 1.0][0], height=[1.0, 1.0][1],
    ori=0.0, pos=[0,0],
    lineWidth=1.0,     colorSpace='rgb',  lineColor='green', fillColor='green',
    opacity=None, depth=-9.0, interpolate=True)
noRect = visual.Rect(
    win=win, name='noRect',
    width=[1.0, 1.0][0], height=[1.0, 1.0][1],
    ori=0.0, pos=[0,0],
    lineWidth=1.0,     colorSpace='rgb',  lineColor='red', fillColor='red',
    opacity=None, depth=-10.0, interpolate=True)
dontknowRect = visual.Rect(
    win=win, name='dontknowRect',
    width=[1.0, 1.0][0], height=[1.0, 1.0][1],
    ori=0.0, pos=[0,0],
    lineWidth=1.0,     colorSpace='rgb',  lineColor='blue', fillColor='blue',
    opacity=None, depth=-11.0, interpolate=True)
stroopStringStim = visual.TextStim(win=win, name='stroopStringStim',
    text='',
    font='Open Sans',
    pos=[0,0], height=0.02, wrapWidth=None, ori=1.0, 
    color='white', colorSpace='rgb', opacity=None, 
    languageStyle='LTR',
    depth=-12.0);

# Initialize components for Routine "complete"
completeClock = core.Clock()
thankyouimage = visual.ImageStim(
    win=win,
    name='thankyouimage', 
    image='thankyouimage.png', mask=None,
    ori=0.0, pos=(0, 0), size=(0.95, 0.95),
    color=[1,1,1], colorSpace='rgb', opacity=None,
    flipHoriz=False, flipVert=False,
    texRes=128.0, interpolate=True, depth=0.0)

# Create some handy timers
globalClock = core.Clock()  # to track the time since experiment started
routineTimer = core.CountdownTimer()  # to track time remaining of each (non-slip) routine 

# ------Prepare to start Routine "instructions"-------
continueRoutine = True
# update component parameters for each repeat
# keep track of which components have finished
instructionsComponents = [instructionsImage]
for thisComponent in instructionsComponents:
    thisComponent.tStart = None
    thisComponent.tStop = None
    thisComponent.tStartRefresh = None
    thisComponent.tStopRefresh = None
    if hasattr(thisComponent, 'status'):
        thisComponent.status = NOT_STARTED
# reset timers
t = 0
_timeToFirstFrame = win.getFutureFlipTime(clock="now")
instructionsClock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
frameN = -1

# -------Run Routine "instructions"-------
while continueRoutine:
    # get current time
    t = instructionsClock.getTime()
    tThisFlip = win.getFutureFlipTime(clock=instructionsClock)
    tThisFlipGlobal = win.getFutureFlipTime(clock=None)
    frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
    # update/draw components on each frame
    
    # *instructionsImage* updates
    if instructionsImage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
        # keep track of start time/frame for later
        instructionsImage.frameNStart = frameN  # exact frame index
        instructionsImage.tStart = t  # local t and not account for scr refresh
        instructionsImage.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(instructionsImage, 'tStartRefresh')  # time at next scr refresh
        instructionsImage.setAutoDraw(True)
    buttons = mouseClicks.getPressed()
    if sum(buttons) > 0:  # state changed to a new click
        continueRoutine = False
            
    
    
    # check for quit (typically the Esc key)
    if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
        core.quit()
    
    # check if all components have finished
    if not continueRoutine:  # a component has requested a forced-end of Routine
        break
    continueRoutine = False  # will revert to True if at least one component still running
    for thisComponent in instructionsComponents:
        if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
            continueRoutine = True
            break  # at least one component has not yet finished
    
    # refresh the screen
    if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
        win.flip()

# -------Ending Routine "instructions"-------
for thisComponent in instructionsComponents:
    if hasattr(thisComponent, "setAutoDraw"):
        thisComponent.setAutoDraw(False)
thisExp.addData('instructionsImage.started', instructionsImage.tStartRefresh)
thisExp.addData('instructionsImage.stopped', instructionsImage.tStopRefresh)
# the Routine "instructions" was not non-slip safe, so reset the non-slip timer
routineTimer.reset()

# ------Prepare to start Routine "preprac"-------
continueRoutine = True
# update component parameters for each repeat
#experimentData = practiceDataSv
infoEndTxt = "Click Screen To Start A Practice Trial"
isPractice = True
# keep track of which components have finished
prepracComponents = []
for thisComponent in prepracComponents:
    thisComponent.tStart = None
    thisComponent.tStop = None
    thisComponent.tStartRefresh = None
    thisComponent.tStopRefresh = None
    if hasattr(thisComponent, 'status'):
        thisComponent.status = NOT_STARTED
# reset timers
t = 0
_timeToFirstFrame = win.getFutureFlipTime(clock="now")
prepracClock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
frameN = -1

# -------Run Routine "preprac"-------
while continueRoutine:
    # get current time
    t = prepracClock.getTime()
    tThisFlip = win.getFutureFlipTime(clock=prepracClock)
    tThisFlipGlobal = win.getFutureFlipTime(clock=None)
    frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
    # update/draw components on each frame
    
    # check for quit (typically the Esc key)
    if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
        core.quit()
    
    # check if all components have finished
    if not continueRoutine:  # a component has requested a forced-end of Routine
        break
    continueRoutine = False  # will revert to True if at least one component still running
    for thisComponent in prepracComponents:
        if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
            continueRoutine = True
            break  # at least one component has not yet finished
    
    # refresh the screen
    if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
        win.flip()

# -------Ending Routine "preprac"-------
for thisComponent in prepracComponents:
    if hasattr(thisComponent, "setAutoDraw"):
        thisComponent.setAutoDraw(False)
# the Routine "preprac" was not non-slip safe, so reset the non-slip timer
routineTimer.reset()

# set up handler to look after randomisation of conditions etc
pracPattern = data.TrialHandler(nReps=1.0, method='sequential', 
    extraInfo=expInfo, originPath=-1,
    trialList=data.importConditions('conditions.csv'),
    seed=None, name='pracPattern')
thisExp.addLoop(pracPattern)  # add the loop to the experiment
thisPracPattern = pracPattern.trialList[0]  # so we can initialise stimuli with some values
# abbreviate parameter names if possible (e.g. rgb = thisPracPattern.rgb)
if thisPracPattern != None:
    for paramName in thisPracPattern:
        exec('{} = thisPracPattern[paramName]'.format(paramName))

for thisPracPattern in pracPattern:
    currentLoop = pracPattern
    # abbreviate parameter names if possible (e.g. rgb = thisPracPattern.rgb)
    if thisPracPattern != None:
        for paramName in thisPracPattern:
            exec('{} = thisPracPattern[paramName]'.format(paramName))
    
    # set up handler to look after randomisation of conditions etc
    pracLoop = data.TrialHandler(nReps=1.0, method='sequential', 
        extraInfo=expInfo, originPath=-1,
        trialList=data.importConditions('pracTrialSteps.csv'),
        seed=None, name='pracLoop')
    thisExp.addLoop(pracLoop)  # add the loop to the experiment
    thisPracLoop = pracLoop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisPracLoop.rgb)
    if thisPracLoop != None:
        for paramName in thisPracLoop:
            exec('{} = thisPracLoop[paramName]'.format(paramName))
    
    for thisPracLoop in pracLoop:
        currentLoop = pracLoop
        # abbreviate parameter names if possible (e.g. rgb = thisPracLoop.rgb)
        if thisPracLoop != None:
            for paramName in thisPracLoop:
                exec('{} = thisPracLoop[paramName]'.format(paramName))
        
        # ------Prepare to start Routine "trialIntro"-------
        continueRoutine = True
        # update component parameters for each repeat
        
        helpText = "Drive the car, avoid the rocks, check for messages"
        
        mouseClicks.status = STARTED
        helpTextStrin.setText(helpText)
        clickToBegin.setText(infoEndTxt)
        # keep track of which components have finished
        trialIntroComponents = [helpTextStrin, clickToBegin]
        for thisComponent in trialIntroComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        trialIntroClock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
        frameN = -1
        
        # -------Run Routine "trialIntro"-------
        while continueRoutine:
            # get current time
            t = trialIntroClock.getTime()
            tThisFlip = win.getFutureFlipTime(clock=trialIntroClock)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            if mouseClicks.status == STARTED:  # only update if started and not finished!
                buttons = mouseClicks.getPressed()
                if sum(buttons) > 0:  # state changed to a new click
                    # check if the mouse was inside our 'clickable' objects
                    continueRoutine = False
            
            # *helpTextStrin* updates
            if helpTextStrin.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                helpTextStrin.frameNStart = frameN  # exact frame index
                helpTextStrin.tStart = t  # local t and not account for scr refresh
                helpTextStrin.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(helpTextStrin, 'tStartRefresh')  # time at next scr refresh
                helpTextStrin.setAutoDraw(True)
            
            # *clickToBegin* updates
            if clickToBegin.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                clickToBegin.frameNStart = frameN  # exact frame index
                clickToBegin.tStart = t  # local t and not account for scr refresh
                clickToBegin.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(clickToBegin, 'tStartRefresh')  # time at next scr refresh
                clickToBegin.setAutoDraw(True)
            
            # check for quit (typically the Esc key)
            if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
                core.quit()
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in trialIntroComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # -------Ending Routine "trialIntro"-------
        for thisComponent in trialIntroComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        clickToBegin.setAutoDraw(False)
        pracLoop.addData('helpTextStrin.started', helpTextStrin.tStartRefresh)
        pracLoop.addData('helpTextStrin.stopped', helpTextStrin.tStopRefresh)
        pracLoop.addData('clickToBegin.started', clickToBegin.tStartRefresh)
        pracLoop.addData('clickToBegin.stopped', clickToBegin.tStopRefresh)
        # the Routine "trialIntro" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # ------Prepare to start Routine "trial"-------
        continueRoutine = True
        # update component parameters for each repeat
        
        prevClosestMidY=0
        
        numLeftRocks  = numbolders
        numRightRocks = numbolders
            
        phoneXsz = phoneYsz * 0.611
        
        bolderSpeed = 0.001
        speedStep   = 0.001
        steerStep   = 0.01
        
        odometerStr = str(0.0) + "MPH"
        
        scaleScreenHeight = (1/carLen)*5
        
        carmxmsec=(carmxkmh*1000)/(60*60)
        
        # an acceleration of 0.01125 m/sec equivalent to 0-90km/h in 8sec
        #carmxaccel=0.01125/(1/frameDur) # 0.00015 @ 75hz
        
        # an acceleration of 0.01125 m/sec equivalent to 0-90km/h in 20sec
        carmxaccel=0.0045/(1/frameDur) # 0.00015 @ 75hz
        
        
        
        maxBoulderSpeed = (carmxmsec/scaleScreenHeight)/(1/frameDur)
        
        # Create random locations
        totalObjects = numLeftRocks + numRightRocks
        
        keepGoing = True
        
        #prevClosestMidY
        midRoadsX = []
        midRoadsY = []
        
        yGap = ((ylimMx-ylimMn)/numbolders);
        for ystep in range(numbolders):
            midRoadsY.append(ylimMx-(ystep*yGap))
        
        leftRocks  = []
        rightRocks = []
        
        #steerX = (xlimMn+xlimMx)/2
        
        for countNum in range(numLeftRocks):
        
            keepGoing = True
            while keepGoing:
                tooClose = False
            
                if countNum==0:
                    midX = uniform(xlimMn, xlimMx)
                else:
                    midX = uniform(-xerr,xerr)+midRoadsX[-1]
        
                if (midX+(roadWidth/2))>xlimMx:
                    tooClose = True
                if (midX-(roadWidth/2))<xlimMn:
                    tooClose = True
        
                if tooClose==False:
                    keepGoing = False
                    
            midRoadsX.append(midX)
        
        #print(midRoadsX)
        #print(midRoadsY)
        
        noOverlap = False
        mouseNotified = False
        
        x, y = [None, None]
        
        # setup some python lists for storing info about the mouseClicks
        gotValidClick = False  # until a click is received
        
        
        staticTime = 2 # stationary at beginning
        endRoutineAt = trialSec+staticTime # 1 minute timeout
        responseStartTime = staticTime*0.1
        
        speedLimitChange = responseStartTime + speedlimitinterval
        shuffle(speedLimits)
        currSpeedLimit = speedLimits[0]*1
        #responseStartTime = staticTime+movingTime
        #responseStartTime = 0
        
        
        carX = midRoadsX[-1]
        
        numClicked = 0
        numCorrectClicked = 0
        
        leftObjs= []
        rightObjs= []
        
        #currBugName currBugNameTarg currBugNameDist
        
        rockName = 'rock.png'
        
        locIndx = 0
        
        for bNum in range(numbolders):
            leftObjs.append(visual.ImageStim(
            win=win,
            name=rockName, 
            image=rockName, mask=None,
            ori=0, pos=[midRoadsX[bNum]-(roadWidth/2), midRoadsY[bNum]], size=obSizes,
            color=[1,1,1], colorSpace='rgb', opacity=1,
            flipHoriz=False, flipVert=False,
            texRes=128, interpolate=True, depth=0.0))
            leftObjs[-1].clicked = False    
            locIndx = locIndx + 1
        
            rightObjs.append(visual.ImageStim(
            win=win,
            name=rockName, 
            image=rockName, mask=None,
            ori=0, pos=[midRoadsX[bNum]+(roadWidth/2), midRoadsY[bNum]], size=obSizes,
            color=[1,1,1], colorSpace='rgb', opacity=1,
            flipHoriz=False, flipVert=False,
            texRes=128, interpolate=True, depth=0.0))
            rightObjs[-1].clicked = False    
            locIndx = locIndx + 1
        
        
        #steerBitPos = []
        #steerBitCols = []
        #steerOffsets = [-steerSection, 0, steerSection]
        #steerLocs   = [ 'tl', 'tm', 'tr', 'mr', 'br', 'bm', 'bl', 'ml', 'mm']
        #steerRotIndx= [[0,2], [1,2],[2,2],[2,1],[2,0],[1,0],[0,0],[0,1],[1,1]]
        #colWheel=[[1.00,0.00,0.00],[1.00,0.86,0.00],[0.29,1.00,0.00],[0.00,1.00,0.57],[0.00,0.57,1.00],[0.29,0.00,1.00],[1.00,0.00,0.86],[1.00,0.00,0.00],[0.50,0.50,0.50]]
        #
        #steeringBits = []
        #for steerIndx in range(9):
        #    currPos = [steerOffsets[steerRotIndx[steerIndx][0]]+steerX, steerOffsets[steerRotIndx[steerIndx][1]]+steerY ]
        #    currPos = [ steerX + (steerOffsets[steerRotIndx[steerIndx][0]]), steerY + steerOffsets[steerRotIndx[steerIndx][1]] ]
        #steerX
        #    steeringBits.append(visual.Rect(
        #    win=win, name=steerLocs[steerIndx],
        #    #width=(steerSection, steerSection)[0], height=(steerSection, steerSection)[1],
        #    width=steerSection, height=steerSection,    
        #    ori=0.0, pos=currPos,
        #    lineWidth=1.0,     colorSpace='rgb',  lineColor=colWheel[steerIndx], fillColor=colWheel[steerIndx],
        #    opacity=0.5, depth=-4.0, interpolate=True))
        #    steeringBits[-1].clicked = False    
        
            
        #steerX = 0
        #steerY = -0.42
        #steerSz = 0.15
        #steerSection = 0.15/3
        #steerOffsets = [-steerSection, 0, steerSection]
            
        #manualComponents = leftObjs
        for thisComponent in leftObjs:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            thisComponent.status = NOT_STARTED
        
        #manualComponents = rightObjs
        for thisComponent in rightObjs:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            thisComponent.status = NOT_STARTED
        
        #for thisComponent in steeringBits:
        #    thisComponent.tStart = None
        #    thisComponent.tStop = None
        #    thisComponent.tStartRefresh = None
        #    thisComponent.tStopRefresh = None
        #    thisComponent.status = NOT_STARTED
        
        mouseClicks.status = NOT_STARTED
        
        
        shuffle(stroopStimuli)
        shuffle(stroopIntervals)
        
        nextStroopTime = stroopIntervals[0] + trialClock.getTime()
        nextStroopStim = stroopStimuli[0]
        
        stroopTxt = ''
        stroopColour = ''
        carimage.setSize((carWid, carLen))
        speedlimittext.setPos((signX, signY))
        phoneImage.setPos((phoneX, phoneY))
        phoneImage.setSize((phoneXsz, phoneYsz))
        yesRect.setPos((phoneX-(phoneXsz/3.2), phoneY-(phoneYsz/2.3)))
        yesRect.setSize((phoneXsz/3.4, phoneYsz/12))
        noRect.setPos((phoneX+(phoneXsz/3.2), phoneY-(phoneYsz/2.3)))
        noRect.setSize((phoneXsz/3.4, phoneYsz/12))
        dontknowRect.setPos((phoneX, phoneY-(phoneYsz/2.3)))
        dontknowRect.setSize((phoneXsz/3.4, phoneYsz/12))
        stroopStringStim.setOri(0.0)
        # keep track of which components have finished
        trialComponents = [steeringimage, carimage, joyLocation, odometerText, redcircle, whitecircle, speedlimittext, phoneImage, yesRect, noRect, dontknowRect, stroopStringStim]
        for thisComponent in trialComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        trialClock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
        frameN = -1
        
        # -------Run Routine "trial"-------
        while continueRoutine:
            # get current time
            t = trialClock.getTime()
            tThisFlip = win.getFutureFlipTime(clock=trialClock)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            #currBugName currBugNameTarg currBugNameDist
            
            # get current time
            t = trialClock.getTime()
            #ThisFlip = win.getFutureFlipTime(clock=trialClock)
            #tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            
            for bNum in range(numbolders):
                # target not started so make it visible
                if leftObjs[bNum].status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    leftObjs[bNum].tStart = t  # local t and not account for scr refresh
                    leftObjs[bNum].frameNStart = frameN  # exact frame index
                    leftObjs[bNum].setAutoDraw(True)
                   
                if rightObjs[bNum].status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    rightObjs[bNum].tStart = t  # local t and not account for scr refresh
                    rightObjs[bNum].frameNStart = frameN  # exact frame index
                    rightObjs[bNum].setAutoDraw(True)
            
            
            #and t<responseStartTime
            
                # should the target be moving, if so calculate movement and apply
                if t>staticTime:
                   currPos = [midRoadsX[bNum]-(roadWidth/2), midRoadsY[bNum]];
                   currPos[1] = currPos[1] - bolderSpeed;
                   leftObjs[bNum].setPos(currPos, log=False)
            
                   currPos = [midRoadsX[bNum]+(roadWidth/2), midRoadsY[bNum]]
                   currPos[1] = currPos[1] - bolderSpeed;
                   rightObjs[bNum].setPos(currPos, log=False)
                
                   midRoadsY[bNum] = currPos[1]
            
                # off the bottom of the arena?
                if midRoadsY[bNum] < ylimMn:
                    
                    if bNum==numbolders-1:
                        midRoadsY[bNum] = midRoadsY[0] + yGap
                        prevX = midRoadsX[0]
                    else:
                        midRoadsY[bNum] = midRoadsY[bNum+1] + yGap
                        prevX = midRoadsX[bNum+1]
            
                    keepGoing = True
                    while keepGoing:
                        tooClose = False
                    
                        newX = uniform(-xerr,xerr)+prevX
            
                        if (newX+(roadWidth/2))>xlimMx:
                            tooClose = True
                        if (newX-(roadWidth/2))<xlimMn:
                            tooClose = True
                        if tooClose==False:
                            keepGoing = False
                            
                    midRoadsX[bNum] = newX
            
            
            #for steerbit in range(9):
            #    if steeringBits[steerbit].status == NOT_STARTED and t >= 0.0-frameTolerance:
            #        steeringBits[steerbit].tStart = t  # local t and not account for scr refresh
            #        steeringBits[steerbit].frameNStart = frameN  # exact frame index
            #        steeringBits[steerbit].setAutoDraw(True)
            
            
            # Change the speed limit?
            
            if t>=speedLimitChange:
            
                shuffle(speedLimits)
            
                currSpeedLimit = speedLimits[0]*1
                
                # next speed change
                speedLimitChange = speedLimitChange + speedlimitinterval
            
            
            
            #responsesDue = True
            responsesDue = mouseClicks.status == NOT_STARTED and t >= responseStartTime-frameTolerance
            
            if responsesDue:
                
                # add a condition here where we only allow responses and movement stopping when items aren't overlapping?
                
                # keep track of start time/frame for later
                mouseClicks.frameNStart = frameN  # exact frame index
                mouseClicks.tStart = t  # local t and not account for scr refresh
                #mouseClicks.tStartRefresh = tThisFlipGlobal  # on global time
                #win.timeOnFlip(mouseClicks, 'tStartRefresh')  # time at next scr refresh
                mouseClicks.status = STARTED
                mouseClicks.mouseClock.reset()
                prevButtonState = mouseClicks.getPressed()  # if button is down already this ISN'T a new click
                mouseNotified=True
            #    print_to_stderr(str(t))
            #    print_to_stderr("mouse started")
                
                
            #gotValidClick = False
            #try:
            #    iter(['tl','tm','tr','mr','br','bm','bl','ml','mm'])
            #    clickableList = ['tl','tm','tr','mr','br','bm','bl','ml','mm']
            #except:
            #    clickableList = [['tl','tm','tr','mr','br','bm','bl','ml','mm']]
            #for obj in clickableList:
            #    if obj.contains(tempmouse):
            #        gotValidClick = True
            #        tempmouse.clicked_name.append(obj.name)    
                
                
            #if mouseClicks.status == STARTED and numClicked < numTarg:  # only update if started and not finished!
            if mouseClicks.status == STARTED:
                 joyOpacity = 0
            
                 buttons = mouseClicks.getPressed()
                 if (buttons != prevButtonState) or True:  # button state changed?
            
                     prevButtonState = buttons
                     if sum(buttons) > 0:  # state changed to a new click
                        # check if the mouse was inside our 'clickable' objects
                         #print('mouse clicked!')
                         #print(mouseClicks.clicked_name[0])
                        
                         gotValidClick = False
                         #continueRoutine = False
                         #try:
                         #   iter(steeringBits)
                         #   clickableList = steeringBits
                         #except:
                         #   clickableList = steeringBits
             
                         try:
                            #iter(steeringimage)
                            clickableList = [steeringimage]
                         except:
                            clickableList = [steeringimage]
                        
                         mouseClicks.clicked_name = []
                         for obj in clickableList:
                            if obj.contains(mouseClicks):
                                gotValidClick = True
                                mouseClicks.clicked_name.append(obj.name)  
            
            #             print(mouseClicks.clicked_name)
            
                         if len(mouseClicks.clicked_name)>0:
            
            #                 print(mouseClicks)
            
                             if mouseClicks.clicked_name[0]=='steeringimage': # joystick touched
                                
                                mouseXY=mouseClicks.getPos()
            
                                #print('steerX=' + str(steerX))
                                joyX = mouseXY[0]
                                #print('joyX=' + str(joyX))
                                
                                joyY = mouseXY[1]
            
                                joyXdiff = joyX-steerX
                                joyYdiff = joyY-steerY
                                
                                #print('joyXdiff=' + str(joyXdiff))
                                xResp = joyXdiff/(steerSz/2)
                                
                                #print('xresp = ' + str(xResp))
                                yResp = joyYdiff/(steerSz/2)
                                #print('yresp = ' + str(yResp))
                                
                                joyOpacity = 1
             #                   print(joyXdiff)
             #                   print(joyYdiff)
                                bolderSpeed = bolderSpeed + (yResp*carmxaccel)
                                carX = carX + (xResp*steerStep)
            
                         if bolderSpeed<0:
                             bolderSpeed = 0
                             
                         if bolderSpeed>maxBoulderSpeed:
                            bolderSpeed = maxBoulderSpeed;
            
            
            
            metresPerSec = (bolderSpeed*scaleScreenHeight)*(1/frameDur)
            mph = metresPerSec *  2.2369;
            odometerStr = str(int(mph)) + "MPH"
            
            odometerColour = 'green'
            if int(mph) > currSpeedLimit:
                odometerColour = 'red'
            
            # Save data about road position relative to middle of the road?
            
            #prevClosestMidY
            
            for rangeBolderIndx in range(len(midRoadsY)):
                if rangeBolderIndx == 0:
                    bestIndx = rangeBolderIndx
                    currDist = abs(carY-midRoadsY[rangeBolderIndx])
                else:
                    newDist =  abs(carY-midRoadsY[rangeBolderIndx])
                    if newDist < currDist:
                        currDist = newDist
                        bestIndx = rangeBolderIndx
            
            if prevClosestMidY != bestIndx:
                #print("writing data...")
                currCarErr = midRoadsX[bestIndx]-carX
                prevClosestMidY = bestIndx
                thisExp.addData('currCarXErr', currCarErr)
                thisExp.addData('trialClock', t)
                thisExp.addData('currMPH', mph)
                thisExp.addData('currSpeedLimit',currSpeedLimit)
                thisExp.nextEntry()
            
            
            
            
            #             for obj in clickableList:
            #                if obj.contains(mouseClicks):  
            #                    obj.mouseClicks = []
            #                    print(obj)
            #                    #mouseClicks.clicked_name.append(obj.name)
            #                    print("Mouse Pressed")
            #                    print(obj.name)
            #                    
            #                    if mouseClicks.clicked_name=='tm':
            #                        #speed up
            #                        bolderSpeed = bolderSpeed + speedStep
            #                        print('speeding up')
            #                        print(bolderSpeed)
            #                    if obj.name=='bm':
            #                        #speed up
            #                        bolderSpeed = bolderSpeed - speedStep                    
            #                        print('slowing down')
            #                        print(bolderSpeed)
            #                    #obj.setImage(obj.name) 
            #                    if obj.clicked == False:
            #                        obj.clicked = True
            #                        numClicked = numClicked + 1
            #                        numCorrectClicked = numCorrectClicked + 1
            #                        if numClicked >= numTarg:
            #                            gotValidClick = True
            #                            endRoutineAt = t+pauseAfterChangeAndClick
            #                        
            #
            
            if t > nextStroopTime:
                stroopTxt = nextStroopStim[0]
                stroopColour = nextStroopStim[1]
            
            #if t 
            #nextStroopTime = stroopIntervals[0] + trialClock.getTime()
            #nextStroopStim = stroopStimuli[0]
            
            
            
            if t > endRoutineAt:  # abort routine on response
                continueRoutine = False
            
            
            
            # *steeringimage* updates
            if steeringimage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                steeringimage.frameNStart = frameN  # exact frame index
                steeringimage.tStart = t  # local t and not account for scr refresh
                steeringimage.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(steeringimage, 'tStartRefresh')  # time at next scr refresh
                steeringimage.setAutoDraw(True)
            
            # *carimage* updates
            if carimage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                carimage.frameNStart = frameN  # exact frame index
                carimage.tStart = t  # local t and not account for scr refresh
                carimage.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(carimage, 'tStartRefresh')  # time at next scr refresh
                carimage.setAutoDraw(True)
            if carimage.status == STARTED:  # only update if drawing
                carimage.setPos((carX, carY), log=False)
            
            # *joyLocation* updates
            if joyLocation.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                joyLocation.frameNStart = frameN  # exact frame index
                joyLocation.tStart = t  # local t and not account for scr refresh
                joyLocation.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(joyLocation, 'tStartRefresh')  # time at next scr refresh
                joyLocation.setAutoDraw(True)
            if joyLocation.status == STARTED:  # only update if drawing
                joyLocation.setOpacity(joyOpacity, log=False)
                joyLocation.setPos((joyX, joyY), log=False)
            
            # *odometerText* updates
            if odometerText.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                odometerText.frameNStart = frameN  # exact frame index
                odometerText.tStart = t  # local t and not account for scr refresh
                odometerText.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(odometerText, 'tStartRefresh')  # time at next scr refresh
                odometerText.setAutoDraw(True)
            if odometerText.status == STARTED:  # only update if drawing
                odometerText.setColor(odometerColour, colorSpace='rgb', log=False)
                odometerText.setText(odometerStr, log=False)
            
            # *redcircle* updates
            if redcircle.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                redcircle.frameNStart = frameN  # exact frame index
                redcircle.tStart = t  # local t and not account for scr refresh
                redcircle.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(redcircle, 'tStartRefresh')  # time at next scr refresh
                redcircle.setAutoDraw(True)
            
            # *whitecircle* updates
            if whitecircle.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                whitecircle.frameNStart = frameN  # exact frame index
                whitecircle.tStart = t  # local t and not account for scr refresh
                whitecircle.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(whitecircle, 'tStartRefresh')  # time at next scr refresh
                whitecircle.setAutoDraw(True)
            
            # *speedlimittext* updates
            if speedlimittext.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                speedlimittext.frameNStart = frameN  # exact frame index
                speedlimittext.tStart = t  # local t and not account for scr refresh
                speedlimittext.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(speedlimittext, 'tStartRefresh')  # time at next scr refresh
                speedlimittext.setAutoDraw(True)
            if speedlimittext.status == STARTED:  # only update if drawing
                speedlimittext.setText(currSpeedLimit, log=False)
            
            # *phoneImage* updates
            if phoneImage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                phoneImage.frameNStart = frameN  # exact frame index
                phoneImage.tStart = t  # local t and not account for scr refresh
                phoneImage.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(phoneImage, 'tStartRefresh')  # time at next scr refresh
                phoneImage.setAutoDraw(True)
            
            # *yesRect* updates
            if yesRect.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                yesRect.frameNStart = frameN  # exact frame index
                yesRect.tStart = t  # local t and not account for scr refresh
                yesRect.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(yesRect, 'tStartRefresh')  # time at next scr refresh
                yesRect.setAutoDraw(True)
            
            # *noRect* updates
            if noRect.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                noRect.frameNStart = frameN  # exact frame index
                noRect.tStart = t  # local t and not account for scr refresh
                noRect.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(noRect, 'tStartRefresh')  # time at next scr refresh
                noRect.setAutoDraw(True)
            
            # *dontknowRect* updates
            if dontknowRect.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                dontknowRect.frameNStart = frameN  # exact frame index
                dontknowRect.tStart = t  # local t and not account for scr refresh
                dontknowRect.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(dontknowRect, 'tStartRefresh')  # time at next scr refresh
                dontknowRect.setAutoDraw(True)
            
            # *stroopStringStim* updates
            if stroopStringStim.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                stroopStringStim.frameNStart = frameN  # exact frame index
                stroopStringStim.tStart = t  # local t and not account for scr refresh
                stroopStringStim.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(stroopStringStim, 'tStartRefresh')  # time at next scr refresh
                stroopStringStim.setAutoDraw(True)
            if stroopStringStim.status == STARTED:  # only update if drawing
                stroopStringStim.setColor(stroopColour, colorSpace='rgb', log=False)
                stroopStringStim.setPos((phoneX, phoneY), log=False)
                stroopStringStim.setText(stroopTxt, log=False)
            
            # check for quit (typically the Esc key)
            if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
                core.quit()
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in trialComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # -------Ending Routine "trial"-------
        for thisComponent in trialComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        
        #experimentData.append([pattName, pattNameRed, pattNameGreen, storedLevels, storedScores, storedComplete])
        #pattNameIndx = 0
        #distNameIndx = 1
        #targNameIndx = 2
        #levelsIndx   = 3 - current stimulus level
        #scoresIndx   = 4 - ratio of target to number of target selections, 1 = 100 complete
        #completeIndx = 5 - 1 = level complete, 0 = level incomplete
        
        #experimentData[patNum][scoresIndx].append(numCorrectClicked/numTarg)
        #experimentData[patNum][completeIndx].append(numCorrectClicked)
        
        #if experimentData[patNum][scoresIndx][-1] >= 1:
        #    experimentData[patNum][completeIndx].append(1)
        #else:
        #    experimentData[patNum][completeIndx].append(0)
            
        thisExp.addData('isPractice', isPractice)
        thisExp.addData('info', '"' + infoTxt + '"')
        
        
        #for tNum in range(numTarg):
        #    targObjs[tNum].clearTextures()
            
        #for dNum in range(numDist):
        #    distObjs[dNum].clearTextures()
        
               
        for thisComponent in rightObjs:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
                
        for thisComponent in leftObjs:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)        
        pracLoop.addData('steeringimage.started', steeringimage.tStartRefresh)
        pracLoop.addData('steeringimage.stopped', steeringimage.tStopRefresh)
        pracLoop.addData('carimage.started', carimage.tStartRefresh)
        pracLoop.addData('carimage.stopped', carimage.tStopRefresh)
        pracLoop.addData('joyLocation.started', joyLocation.tStartRefresh)
        pracLoop.addData('joyLocation.stopped', joyLocation.tStopRefresh)
        pracLoop.addData('odometerText.started', odometerText.tStartRefresh)
        pracLoop.addData('odometerText.stopped', odometerText.tStopRefresh)
        pracLoop.addData('redcircle.started', redcircle.tStartRefresh)
        pracLoop.addData('redcircle.stopped', redcircle.tStopRefresh)
        pracLoop.addData('whitecircle.started', whitecircle.tStartRefresh)
        pracLoop.addData('whitecircle.stopped', whitecircle.tStopRefresh)
        pracLoop.addData('speedlimittext.started', speedlimittext.tStartRefresh)
        pracLoop.addData('speedlimittext.stopped', speedlimittext.tStopRefresh)
        pracLoop.addData('phoneImage.started', phoneImage.tStartRefresh)
        pracLoop.addData('phoneImage.stopped', phoneImage.tStopRefresh)
        pracLoop.addData('yesRect.started', yesRect.tStartRefresh)
        pracLoop.addData('yesRect.stopped', yesRect.tStopRefresh)
        pracLoop.addData('noRect.started', noRect.tStartRefresh)
        pracLoop.addData('noRect.stopped', noRect.tStopRefresh)
        pracLoop.addData('dontknowRect.started', dontknowRect.tStartRefresh)
        pracLoop.addData('dontknowRect.stopped', dontknowRect.tStopRefresh)
        pracLoop.addData('stroopStringStim.started', stroopStringStim.tStartRefresh)
        pracLoop.addData('stroopStringStim.stopped', stroopStringStim.tStopRefresh)
        # the Routine "trial" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
    # completed 1.0 repeats of 'pracLoop'
    
    thisExp.nextEntry()
    
# completed 1.0 repeats of 'pracPattern'


# ------Prepare to start Routine "premain"-------
continueRoutine = True
# update component parameters for each repeat
#experimentData = experimentDataSv
infoEndTxt = "Click Screen To Start A Trial"
isPractice = False
# keep track of which components have finished
premainComponents = [mainStudytext]
for thisComponent in premainComponents:
    thisComponent.tStart = None
    thisComponent.tStop = None
    thisComponent.tStartRefresh = None
    thisComponent.tStopRefresh = None
    if hasattr(thisComponent, 'status'):
        thisComponent.status = NOT_STARTED
# reset timers
t = 0
_timeToFirstFrame = win.getFutureFlipTime(clock="now")
premainClock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
frameN = -1

# -------Run Routine "premain"-------
while continueRoutine:
    # get current time
    t = premainClock.getTime()
    tThisFlip = win.getFutureFlipTime(clock=premainClock)
    tThisFlipGlobal = win.getFutureFlipTime(clock=None)
    frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
    # update/draw components on each frame
    
    # *mainStudytext* updates
    if mainStudytext.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
        # keep track of start time/frame for later
        mainStudytext.frameNStart = frameN  # exact frame index
        mainStudytext.tStart = t  # local t and not account for scr refresh
        mainStudytext.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(mainStudytext, 'tStartRefresh')  # time at next scr refresh
        mainStudytext.setAutoDraw(True)
    buttons = mouseClicks.getPressed()
    if sum(buttons) > 0:  # state changed to a new click
        continueRoutine = False
    
    # check for quit (typically the Esc key)
    if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
        core.quit()
    
    # check if all components have finished
    if not continueRoutine:  # a component has requested a forced-end of Routine
        break
    continueRoutine = False  # will revert to True if at least one component still running
    for thisComponent in premainComponents:
        if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
            continueRoutine = True
            break  # at least one component has not yet finished
    
    # refresh the screen
    if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
        win.flip()

# -------Ending Routine "premain"-------
for thisComponent in premainComponents:
    if hasattr(thisComponent, "setAutoDraw"):
        thisComponent.setAutoDraw(False)
thisExp.addData('mainStudytext.started', mainStudytext.tStartRefresh)
thisExp.addData('mainStudytext.stopped', mainStudytext.tStopRefresh)
# the Routine "premain" was not non-slip safe, so reset the non-slip timer
routineTimer.reset()

# set up handler to look after randomisation of conditions etc
trials = data.TrialHandler(nReps=1.0, method='sequential', 
    extraInfo=expInfo, originPath=-1,
    trialList=data.importConditions('trialSteps.csv'),
    seed=None, name='trials')
thisExp.addLoop(trials)  # add the loop to the experiment
thisTrial = trials.trialList[0]  # so we can initialise stimuli with some values
# abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
if thisTrial != None:
    for paramName in thisTrial:
        exec('{} = thisTrial[paramName]'.format(paramName))

for thisTrial in trials:
    currentLoop = trials
    # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
    if thisTrial != None:
        for paramName in thisTrial:
            exec('{} = thisTrial[paramName]'.format(paramName))
    
    # set up handler to look after randomisation of conditions etc
    patterns = data.TrialHandler(nReps=1.0, method='random', 
        extraInfo=expInfo, originPath=-1,
        trialList=data.importConditions('conditions.csv'),
        seed=None, name='patterns')
    thisExp.addLoop(patterns)  # add the loop to the experiment
    thisPattern = patterns.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisPattern.rgb)
    if thisPattern != None:
        for paramName in thisPattern:
            exec('{} = thisPattern[paramName]'.format(paramName))
    
    for thisPattern in patterns:
        currentLoop = patterns
        # abbreviate parameter names if possible (e.g. rgb = thisPattern.rgb)
        if thisPattern != None:
            for paramName in thisPattern:
                exec('{} = thisPattern[paramName]'.format(paramName))
        
        # ------Prepare to start Routine "trialIntro"-------
        continueRoutine = True
        # update component parameters for each repeat
        
        helpText = "Drive the car, avoid the rocks, check for messages"
        
        mouseClicks.status = STARTED
        helpTextStrin.setText(helpText)
        clickToBegin.setText(infoEndTxt)
        # keep track of which components have finished
        trialIntroComponents = [helpTextStrin, clickToBegin]
        for thisComponent in trialIntroComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        trialIntroClock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
        frameN = -1
        
        # -------Run Routine "trialIntro"-------
        while continueRoutine:
            # get current time
            t = trialIntroClock.getTime()
            tThisFlip = win.getFutureFlipTime(clock=trialIntroClock)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            if mouseClicks.status == STARTED:  # only update if started and not finished!
                buttons = mouseClicks.getPressed()
                if sum(buttons) > 0:  # state changed to a new click
                    # check if the mouse was inside our 'clickable' objects
                    continueRoutine = False
            
            # *helpTextStrin* updates
            if helpTextStrin.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                helpTextStrin.frameNStart = frameN  # exact frame index
                helpTextStrin.tStart = t  # local t and not account for scr refresh
                helpTextStrin.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(helpTextStrin, 'tStartRefresh')  # time at next scr refresh
                helpTextStrin.setAutoDraw(True)
            
            # *clickToBegin* updates
            if clickToBegin.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                clickToBegin.frameNStart = frameN  # exact frame index
                clickToBegin.tStart = t  # local t and not account for scr refresh
                clickToBegin.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(clickToBegin, 'tStartRefresh')  # time at next scr refresh
                clickToBegin.setAutoDraw(True)
            
            # check for quit (typically the Esc key)
            if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
                core.quit()
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in trialIntroComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # -------Ending Routine "trialIntro"-------
        for thisComponent in trialIntroComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        clickToBegin.setAutoDraw(False)
        patterns.addData('helpTextStrin.started', helpTextStrin.tStartRefresh)
        patterns.addData('helpTextStrin.stopped', helpTextStrin.tStopRefresh)
        patterns.addData('clickToBegin.started', clickToBegin.tStartRefresh)
        patterns.addData('clickToBegin.stopped', clickToBegin.tStopRefresh)
        # the Routine "trialIntro" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # ------Prepare to start Routine "trial"-------
        continueRoutine = True
        # update component parameters for each repeat
        
        prevClosestMidY=0
        
        numLeftRocks  = numbolders
        numRightRocks = numbolders
            
        phoneXsz = phoneYsz * 0.611
        
        bolderSpeed = 0.001
        speedStep   = 0.001
        steerStep   = 0.01
        
        odometerStr = str(0.0) + "MPH"
        
        scaleScreenHeight = (1/carLen)*5
        
        carmxmsec=(carmxkmh*1000)/(60*60)
        
        # an acceleration of 0.01125 m/sec equivalent to 0-90km/h in 8sec
        #carmxaccel=0.01125/(1/frameDur) # 0.00015 @ 75hz
        
        # an acceleration of 0.01125 m/sec equivalent to 0-90km/h in 20sec
        carmxaccel=0.0045/(1/frameDur) # 0.00015 @ 75hz
        
        
        
        maxBoulderSpeed = (carmxmsec/scaleScreenHeight)/(1/frameDur)
        
        # Create random locations
        totalObjects = numLeftRocks + numRightRocks
        
        keepGoing = True
        
        #prevClosestMidY
        midRoadsX = []
        midRoadsY = []
        
        yGap = ((ylimMx-ylimMn)/numbolders);
        for ystep in range(numbolders):
            midRoadsY.append(ylimMx-(ystep*yGap))
        
        leftRocks  = []
        rightRocks = []
        
        #steerX = (xlimMn+xlimMx)/2
        
        for countNum in range(numLeftRocks):
        
            keepGoing = True
            while keepGoing:
                tooClose = False
            
                if countNum==0:
                    midX = uniform(xlimMn, xlimMx)
                else:
                    midX = uniform(-xerr,xerr)+midRoadsX[-1]
        
                if (midX+(roadWidth/2))>xlimMx:
                    tooClose = True
                if (midX-(roadWidth/2))<xlimMn:
                    tooClose = True
        
                if tooClose==False:
                    keepGoing = False
                    
            midRoadsX.append(midX)
        
        #print(midRoadsX)
        #print(midRoadsY)
        
        noOverlap = False
        mouseNotified = False
        
        x, y = [None, None]
        
        # setup some python lists for storing info about the mouseClicks
        gotValidClick = False  # until a click is received
        
        
        staticTime = 2 # stationary at beginning
        endRoutineAt = trialSec+staticTime # 1 minute timeout
        responseStartTime = staticTime*0.1
        
        speedLimitChange = responseStartTime + speedlimitinterval
        shuffle(speedLimits)
        currSpeedLimit = speedLimits[0]*1
        #responseStartTime = staticTime+movingTime
        #responseStartTime = 0
        
        
        carX = midRoadsX[-1]
        
        numClicked = 0
        numCorrectClicked = 0
        
        leftObjs= []
        rightObjs= []
        
        #currBugName currBugNameTarg currBugNameDist
        
        rockName = 'rock.png'
        
        locIndx = 0
        
        for bNum in range(numbolders):
            leftObjs.append(visual.ImageStim(
            win=win,
            name=rockName, 
            image=rockName, mask=None,
            ori=0, pos=[midRoadsX[bNum]-(roadWidth/2), midRoadsY[bNum]], size=obSizes,
            color=[1,1,1], colorSpace='rgb', opacity=1,
            flipHoriz=False, flipVert=False,
            texRes=128, interpolate=True, depth=0.0))
            leftObjs[-1].clicked = False    
            locIndx = locIndx + 1
        
            rightObjs.append(visual.ImageStim(
            win=win,
            name=rockName, 
            image=rockName, mask=None,
            ori=0, pos=[midRoadsX[bNum]+(roadWidth/2), midRoadsY[bNum]], size=obSizes,
            color=[1,1,1], colorSpace='rgb', opacity=1,
            flipHoriz=False, flipVert=False,
            texRes=128, interpolate=True, depth=0.0))
            rightObjs[-1].clicked = False    
            locIndx = locIndx + 1
        
        
        #steerBitPos = []
        #steerBitCols = []
        #steerOffsets = [-steerSection, 0, steerSection]
        #steerLocs   = [ 'tl', 'tm', 'tr', 'mr', 'br', 'bm', 'bl', 'ml', 'mm']
        #steerRotIndx= [[0,2], [1,2],[2,2],[2,1],[2,0],[1,0],[0,0],[0,1],[1,1]]
        #colWheel=[[1.00,0.00,0.00],[1.00,0.86,0.00],[0.29,1.00,0.00],[0.00,1.00,0.57],[0.00,0.57,1.00],[0.29,0.00,1.00],[1.00,0.00,0.86],[1.00,0.00,0.00],[0.50,0.50,0.50]]
        #
        #steeringBits = []
        #for steerIndx in range(9):
        #    currPos = [steerOffsets[steerRotIndx[steerIndx][0]]+steerX, steerOffsets[steerRotIndx[steerIndx][1]]+steerY ]
        #    currPos = [ steerX + (steerOffsets[steerRotIndx[steerIndx][0]]), steerY + steerOffsets[steerRotIndx[steerIndx][1]] ]
        #steerX
        #    steeringBits.append(visual.Rect(
        #    win=win, name=steerLocs[steerIndx],
        #    #width=(steerSection, steerSection)[0], height=(steerSection, steerSection)[1],
        #    width=steerSection, height=steerSection,    
        #    ori=0.0, pos=currPos,
        #    lineWidth=1.0,     colorSpace='rgb',  lineColor=colWheel[steerIndx], fillColor=colWheel[steerIndx],
        #    opacity=0.5, depth=-4.0, interpolate=True))
        #    steeringBits[-1].clicked = False    
        
            
        #steerX = 0
        #steerY = -0.42
        #steerSz = 0.15
        #steerSection = 0.15/3
        #steerOffsets = [-steerSection, 0, steerSection]
            
        #manualComponents = leftObjs
        for thisComponent in leftObjs:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            thisComponent.status = NOT_STARTED
        
        #manualComponents = rightObjs
        for thisComponent in rightObjs:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            thisComponent.status = NOT_STARTED
        
        #for thisComponent in steeringBits:
        #    thisComponent.tStart = None
        #    thisComponent.tStop = None
        #    thisComponent.tStartRefresh = None
        #    thisComponent.tStopRefresh = None
        #    thisComponent.status = NOT_STARTED
        
        mouseClicks.status = NOT_STARTED
        
        
        shuffle(stroopStimuli)
        shuffle(stroopIntervals)
        
        nextStroopTime = stroopIntervals[0] + trialClock.getTime()
        nextStroopStim = stroopStimuli[0]
        
        stroopTxt = ''
        stroopColour = ''
        carimage.setSize((carWid, carLen))
        speedlimittext.setPos((signX, signY))
        phoneImage.setPos((phoneX, phoneY))
        phoneImage.setSize((phoneXsz, phoneYsz))
        yesRect.setPos((phoneX-(phoneXsz/3.2), phoneY-(phoneYsz/2.3)))
        yesRect.setSize((phoneXsz/3.4, phoneYsz/12))
        noRect.setPos((phoneX+(phoneXsz/3.2), phoneY-(phoneYsz/2.3)))
        noRect.setSize((phoneXsz/3.4, phoneYsz/12))
        dontknowRect.setPos((phoneX, phoneY-(phoneYsz/2.3)))
        dontknowRect.setSize((phoneXsz/3.4, phoneYsz/12))
        stroopStringStim.setOri(0.0)
        # keep track of which components have finished
        trialComponents = [steeringimage, carimage, joyLocation, odometerText, redcircle, whitecircle, speedlimittext, phoneImage, yesRect, noRect, dontknowRect, stroopStringStim]
        for thisComponent in trialComponents:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        trialClock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
        frameN = -1
        
        # -------Run Routine "trial"-------
        while continueRoutine:
            # get current time
            t = trialClock.getTime()
            tThisFlip = win.getFutureFlipTime(clock=trialClock)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            #currBugName currBugNameTarg currBugNameDist
            
            # get current time
            t = trialClock.getTime()
            #ThisFlip = win.getFutureFlipTime(clock=trialClock)
            #tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            
            for bNum in range(numbolders):
                # target not started so make it visible
                if leftObjs[bNum].status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    leftObjs[bNum].tStart = t  # local t and not account for scr refresh
                    leftObjs[bNum].frameNStart = frameN  # exact frame index
                    leftObjs[bNum].setAutoDraw(True)
                   
                if rightObjs[bNum].status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    rightObjs[bNum].tStart = t  # local t and not account for scr refresh
                    rightObjs[bNum].frameNStart = frameN  # exact frame index
                    rightObjs[bNum].setAutoDraw(True)
            
            
            #and t<responseStartTime
            
                # should the target be moving, if so calculate movement and apply
                if t>staticTime:
                   currPos = [midRoadsX[bNum]-(roadWidth/2), midRoadsY[bNum]];
                   currPos[1] = currPos[1] - bolderSpeed;
                   leftObjs[bNum].setPos(currPos, log=False)
            
                   currPos = [midRoadsX[bNum]+(roadWidth/2), midRoadsY[bNum]]
                   currPos[1] = currPos[1] - bolderSpeed;
                   rightObjs[bNum].setPos(currPos, log=False)
                
                   midRoadsY[bNum] = currPos[1]
            
                # off the bottom of the arena?
                if midRoadsY[bNum] < ylimMn:
                    
                    if bNum==numbolders-1:
                        midRoadsY[bNum] = midRoadsY[0] + yGap
                        prevX = midRoadsX[0]
                    else:
                        midRoadsY[bNum] = midRoadsY[bNum+1] + yGap
                        prevX = midRoadsX[bNum+1]
            
                    keepGoing = True
                    while keepGoing:
                        tooClose = False
                    
                        newX = uniform(-xerr,xerr)+prevX
            
                        if (newX+(roadWidth/2))>xlimMx:
                            tooClose = True
                        if (newX-(roadWidth/2))<xlimMn:
                            tooClose = True
                        if tooClose==False:
                            keepGoing = False
                            
                    midRoadsX[bNum] = newX
            
            
            #for steerbit in range(9):
            #    if steeringBits[steerbit].status == NOT_STARTED and t >= 0.0-frameTolerance:
            #        steeringBits[steerbit].tStart = t  # local t and not account for scr refresh
            #        steeringBits[steerbit].frameNStart = frameN  # exact frame index
            #        steeringBits[steerbit].setAutoDraw(True)
            
            
            # Change the speed limit?
            
            if t>=speedLimitChange:
            
                shuffle(speedLimits)
            
                currSpeedLimit = speedLimits[0]*1
                
                # next speed change
                speedLimitChange = speedLimitChange + speedlimitinterval
            
            
            
            #responsesDue = True
            responsesDue = mouseClicks.status == NOT_STARTED and t >= responseStartTime-frameTolerance
            
            if responsesDue:
                
                # add a condition here where we only allow responses and movement stopping when items aren't overlapping?
                
                # keep track of start time/frame for later
                mouseClicks.frameNStart = frameN  # exact frame index
                mouseClicks.tStart = t  # local t and not account for scr refresh
                #mouseClicks.tStartRefresh = tThisFlipGlobal  # on global time
                #win.timeOnFlip(mouseClicks, 'tStartRefresh')  # time at next scr refresh
                mouseClicks.status = STARTED
                mouseClicks.mouseClock.reset()
                prevButtonState = mouseClicks.getPressed()  # if button is down already this ISN'T a new click
                mouseNotified=True
            #    print_to_stderr(str(t))
            #    print_to_stderr("mouse started")
                
                
            #gotValidClick = False
            #try:
            #    iter(['tl','tm','tr','mr','br','bm','bl','ml','mm'])
            #    clickableList = ['tl','tm','tr','mr','br','bm','bl','ml','mm']
            #except:
            #    clickableList = [['tl','tm','tr','mr','br','bm','bl','ml','mm']]
            #for obj in clickableList:
            #    if obj.contains(tempmouse):
            #        gotValidClick = True
            #        tempmouse.clicked_name.append(obj.name)    
                
                
            #if mouseClicks.status == STARTED and numClicked < numTarg:  # only update if started and not finished!
            if mouseClicks.status == STARTED:
                 joyOpacity = 0
            
                 buttons = mouseClicks.getPressed()
                 if (buttons != prevButtonState) or True:  # button state changed?
            
                     prevButtonState = buttons
                     if sum(buttons) > 0:  # state changed to a new click
                        # check if the mouse was inside our 'clickable' objects
                         #print('mouse clicked!')
                         #print(mouseClicks.clicked_name[0])
                        
                         gotValidClick = False
                         #continueRoutine = False
                         #try:
                         #   iter(steeringBits)
                         #   clickableList = steeringBits
                         #except:
                         #   clickableList = steeringBits
             
                         try:
                            #iter(steeringimage)
                            clickableList = [steeringimage]
                         except:
                            clickableList = [steeringimage]
                        
                         mouseClicks.clicked_name = []
                         for obj in clickableList:
                            if obj.contains(mouseClicks):
                                gotValidClick = True
                                mouseClicks.clicked_name.append(obj.name)  
            
            #             print(mouseClicks.clicked_name)
            
                         if len(mouseClicks.clicked_name)>0:
            
            #                 print(mouseClicks)
            
                             if mouseClicks.clicked_name[0]=='steeringimage': # joystick touched
                                
                                mouseXY=mouseClicks.getPos()
            
                                #print('steerX=' + str(steerX))
                                joyX = mouseXY[0]
                                #print('joyX=' + str(joyX))
                                
                                joyY = mouseXY[1]
            
                                joyXdiff = joyX-steerX
                                joyYdiff = joyY-steerY
                                
                                #print('joyXdiff=' + str(joyXdiff))
                                xResp = joyXdiff/(steerSz/2)
                                
                                #print('xresp = ' + str(xResp))
                                yResp = joyYdiff/(steerSz/2)
                                #print('yresp = ' + str(yResp))
                                
                                joyOpacity = 1
             #                   print(joyXdiff)
             #                   print(joyYdiff)
                                bolderSpeed = bolderSpeed + (yResp*carmxaccel)
                                carX = carX + (xResp*steerStep)
            
                         if bolderSpeed<0:
                             bolderSpeed = 0
                             
                         if bolderSpeed>maxBoulderSpeed:
                            bolderSpeed = maxBoulderSpeed;
            
            
            
            metresPerSec = (bolderSpeed*scaleScreenHeight)*(1/frameDur)
            mph = metresPerSec *  2.2369;
            odometerStr = str(int(mph)) + "MPH"
            
            odometerColour = 'green'
            if int(mph) > currSpeedLimit:
                odometerColour = 'red'
            
            # Save data about road position relative to middle of the road?
            
            #prevClosestMidY
            
            for rangeBolderIndx in range(len(midRoadsY)):
                if rangeBolderIndx == 0:
                    bestIndx = rangeBolderIndx
                    currDist = abs(carY-midRoadsY[rangeBolderIndx])
                else:
                    newDist =  abs(carY-midRoadsY[rangeBolderIndx])
                    if newDist < currDist:
                        currDist = newDist
                        bestIndx = rangeBolderIndx
            
            if prevClosestMidY != bestIndx:
                #print("writing data...")
                currCarErr = midRoadsX[bestIndx]-carX
                prevClosestMidY = bestIndx
                thisExp.addData('currCarXErr', currCarErr)
                thisExp.addData('trialClock', t)
                thisExp.addData('currMPH', mph)
                thisExp.addData('currSpeedLimit',currSpeedLimit)
                thisExp.nextEntry()
            
            
            
            
            #             for obj in clickableList:
            #                if obj.contains(mouseClicks):  
            #                    obj.mouseClicks = []
            #                    print(obj)
            #                    #mouseClicks.clicked_name.append(obj.name)
            #                    print("Mouse Pressed")
            #                    print(obj.name)
            #                    
            #                    if mouseClicks.clicked_name=='tm':
            #                        #speed up
            #                        bolderSpeed = bolderSpeed + speedStep
            #                        print('speeding up')
            #                        print(bolderSpeed)
            #                    if obj.name=='bm':
            #                        #speed up
            #                        bolderSpeed = bolderSpeed - speedStep                    
            #                        print('slowing down')
            #                        print(bolderSpeed)
            #                    #obj.setImage(obj.name) 
            #                    if obj.clicked == False:
            #                        obj.clicked = True
            #                        numClicked = numClicked + 1
            #                        numCorrectClicked = numCorrectClicked + 1
            #                        if numClicked >= numTarg:
            #                            gotValidClick = True
            #                            endRoutineAt = t+pauseAfterChangeAndClick
            #                        
            #
            
            if t > nextStroopTime:
                stroopTxt = nextStroopStim[0]
                stroopColour = nextStroopStim[1]
            
            #if t 
            #nextStroopTime = stroopIntervals[0] + trialClock.getTime()
            #nextStroopStim = stroopStimuli[0]
            
            
            
            if t > endRoutineAt:  # abort routine on response
                continueRoutine = False
            
            
            
            # *steeringimage* updates
            if steeringimage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                steeringimage.frameNStart = frameN  # exact frame index
                steeringimage.tStart = t  # local t and not account for scr refresh
                steeringimage.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(steeringimage, 'tStartRefresh')  # time at next scr refresh
                steeringimage.setAutoDraw(True)
            
            # *carimage* updates
            if carimage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                carimage.frameNStart = frameN  # exact frame index
                carimage.tStart = t  # local t and not account for scr refresh
                carimage.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(carimage, 'tStartRefresh')  # time at next scr refresh
                carimage.setAutoDraw(True)
            if carimage.status == STARTED:  # only update if drawing
                carimage.setPos((carX, carY), log=False)
            
            # *joyLocation* updates
            if joyLocation.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                joyLocation.frameNStart = frameN  # exact frame index
                joyLocation.tStart = t  # local t and not account for scr refresh
                joyLocation.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(joyLocation, 'tStartRefresh')  # time at next scr refresh
                joyLocation.setAutoDraw(True)
            if joyLocation.status == STARTED:  # only update if drawing
                joyLocation.setOpacity(joyOpacity, log=False)
                joyLocation.setPos((joyX, joyY), log=False)
            
            # *odometerText* updates
            if odometerText.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                odometerText.frameNStart = frameN  # exact frame index
                odometerText.tStart = t  # local t and not account for scr refresh
                odometerText.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(odometerText, 'tStartRefresh')  # time at next scr refresh
                odometerText.setAutoDraw(True)
            if odometerText.status == STARTED:  # only update if drawing
                odometerText.setColor(odometerColour, colorSpace='rgb', log=False)
                odometerText.setText(odometerStr, log=False)
            
            # *redcircle* updates
            if redcircle.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                redcircle.frameNStart = frameN  # exact frame index
                redcircle.tStart = t  # local t and not account for scr refresh
                redcircle.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(redcircle, 'tStartRefresh')  # time at next scr refresh
                redcircle.setAutoDraw(True)
            
            # *whitecircle* updates
            if whitecircle.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                whitecircle.frameNStart = frameN  # exact frame index
                whitecircle.tStart = t  # local t and not account for scr refresh
                whitecircle.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(whitecircle, 'tStartRefresh')  # time at next scr refresh
                whitecircle.setAutoDraw(True)
            
            # *speedlimittext* updates
            if speedlimittext.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                speedlimittext.frameNStart = frameN  # exact frame index
                speedlimittext.tStart = t  # local t and not account for scr refresh
                speedlimittext.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(speedlimittext, 'tStartRefresh')  # time at next scr refresh
                speedlimittext.setAutoDraw(True)
            if speedlimittext.status == STARTED:  # only update if drawing
                speedlimittext.setText(currSpeedLimit, log=False)
            
            # *phoneImage* updates
            if phoneImage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                phoneImage.frameNStart = frameN  # exact frame index
                phoneImage.tStart = t  # local t and not account for scr refresh
                phoneImage.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(phoneImage, 'tStartRefresh')  # time at next scr refresh
                phoneImage.setAutoDraw(True)
            
            # *yesRect* updates
            if yesRect.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                yesRect.frameNStart = frameN  # exact frame index
                yesRect.tStart = t  # local t and not account for scr refresh
                yesRect.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(yesRect, 'tStartRefresh')  # time at next scr refresh
                yesRect.setAutoDraw(True)
            
            # *noRect* updates
            if noRect.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                noRect.frameNStart = frameN  # exact frame index
                noRect.tStart = t  # local t and not account for scr refresh
                noRect.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(noRect, 'tStartRefresh')  # time at next scr refresh
                noRect.setAutoDraw(True)
            
            # *dontknowRect* updates
            if dontknowRect.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                dontknowRect.frameNStart = frameN  # exact frame index
                dontknowRect.tStart = t  # local t and not account for scr refresh
                dontknowRect.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(dontknowRect, 'tStartRefresh')  # time at next scr refresh
                dontknowRect.setAutoDraw(True)
            
            # *stroopStringStim* updates
            if stroopStringStim.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                stroopStringStim.frameNStart = frameN  # exact frame index
                stroopStringStim.tStart = t  # local t and not account for scr refresh
                stroopStringStim.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(stroopStringStim, 'tStartRefresh')  # time at next scr refresh
                stroopStringStim.setAutoDraw(True)
            if stroopStringStim.status == STARTED:  # only update if drawing
                stroopStringStim.setColor(stroopColour, colorSpace='rgb', log=False)
                stroopStringStim.setPos((phoneX, phoneY), log=False)
                stroopStringStim.setText(stroopTxt, log=False)
            
            # check for quit (typically the Esc key)
            if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
                core.quit()
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in trialComponents:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # -------Ending Routine "trial"-------
        for thisComponent in trialComponents:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        
        #experimentData.append([pattName, pattNameRed, pattNameGreen, storedLevels, storedScores, storedComplete])
        #pattNameIndx = 0
        #distNameIndx = 1
        #targNameIndx = 2
        #levelsIndx   = 3 - current stimulus level
        #scoresIndx   = 4 - ratio of target to number of target selections, 1 = 100 complete
        #completeIndx = 5 - 1 = level complete, 0 = level incomplete
        
        #experimentData[patNum][scoresIndx].append(numCorrectClicked/numTarg)
        #experimentData[patNum][completeIndx].append(numCorrectClicked)
        
        #if experimentData[patNum][scoresIndx][-1] >= 1:
        #    experimentData[patNum][completeIndx].append(1)
        #else:
        #    experimentData[patNum][completeIndx].append(0)
            
        thisExp.addData('isPractice', isPractice)
        thisExp.addData('info', '"' + infoTxt + '"')
        
        
        #for tNum in range(numTarg):
        #    targObjs[tNum].clearTextures()
            
        #for dNum in range(numDist):
        #    distObjs[dNum].clearTextures()
        
               
        for thisComponent in rightObjs:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
                
        for thisComponent in leftObjs:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)        
        patterns.addData('steeringimage.started', steeringimage.tStartRefresh)
        patterns.addData('steeringimage.stopped', steeringimage.tStopRefresh)
        patterns.addData('carimage.started', carimage.tStartRefresh)
        patterns.addData('carimage.stopped', carimage.tStopRefresh)
        patterns.addData('joyLocation.started', joyLocation.tStartRefresh)
        patterns.addData('joyLocation.stopped', joyLocation.tStopRefresh)
        patterns.addData('odometerText.started', odometerText.tStartRefresh)
        patterns.addData('odometerText.stopped', odometerText.tStopRefresh)
        patterns.addData('redcircle.started', redcircle.tStartRefresh)
        patterns.addData('redcircle.stopped', redcircle.tStopRefresh)
        patterns.addData('whitecircle.started', whitecircle.tStartRefresh)
        patterns.addData('whitecircle.stopped', whitecircle.tStopRefresh)
        patterns.addData('speedlimittext.started', speedlimittext.tStartRefresh)
        patterns.addData('speedlimittext.stopped', speedlimittext.tStopRefresh)
        patterns.addData('phoneImage.started', phoneImage.tStartRefresh)
        patterns.addData('phoneImage.stopped', phoneImage.tStopRefresh)
        patterns.addData('yesRect.started', yesRect.tStartRefresh)
        patterns.addData('yesRect.stopped', yesRect.tStopRefresh)
        patterns.addData('noRect.started', noRect.tStartRefresh)
        patterns.addData('noRect.stopped', noRect.tStopRefresh)
        patterns.addData('dontknowRect.started', dontknowRect.tStartRefresh)
        patterns.addData('dontknowRect.stopped', dontknowRect.tStopRefresh)
        patterns.addData('stroopStringStim.started', stroopStringStim.tStartRefresh)
        patterns.addData('stroopStringStim.stopped', stroopStringStim.tStopRefresh)
        # the Routine "trial" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        thisExp.nextEntry()
        
    # completed 1.0 repeats of 'patterns'
    
# completed 1.0 repeats of 'trials'


# ------Prepare to start Routine "complete"-------
continueRoutine = True
# update component parameters for each repeat
mouseClicks.status = STARTED
# keep track of which components have finished
completeComponents = [thankyouimage]
for thisComponent in completeComponents:
    thisComponent.tStart = None
    thisComponent.tStop = None
    thisComponent.tStartRefresh = None
    thisComponent.tStopRefresh = None
    if hasattr(thisComponent, 'status'):
        thisComponent.status = NOT_STARTED
# reset timers
t = 0
_timeToFirstFrame = win.getFutureFlipTime(clock="now")
completeClock.reset(-_timeToFirstFrame)  # t0 is time of first possible flip
frameN = -1

# -------Run Routine "complete"-------
while continueRoutine:
    # get current time
    t = completeClock.getTime()
    tThisFlip = win.getFutureFlipTime(clock=completeClock)
    tThisFlipGlobal = win.getFutureFlipTime(clock=None)
    frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
    # update/draw components on each frame
    
    # *thankyouimage* updates
    if thankyouimage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
        # keep track of start time/frame for later
        thankyouimage.frameNStart = frameN  # exact frame index
        thankyouimage.tStart = t  # local t and not account for scr refresh
        thankyouimage.tStartRefresh = tThisFlipGlobal  # on global time
        win.timeOnFlip(thankyouimage, 'tStartRefresh')  # time at next scr refresh
        thankyouimage.setAutoDraw(True)
    # end when mouse clicked
    
    if mouseClicks.status == STARTED and t > 1.0:  # only update if started and not finished!
        buttons = mouseClicks.getPressed()
        if sum(buttons) > 0:  # state changed to a new click
            # check if the mouse was inside our 'clickable' objects
            continueRoutine = False
    
    # check for quit (typically the Esc key)
    if endExpNow or defaultKeyboard.getKeys(keyList=["escape"]):
        core.quit()
    
    # check if all components have finished
    if not continueRoutine:  # a component has requested a forced-end of Routine
        break
    continueRoutine = False  # will revert to True if at least one component still running
    for thisComponent in completeComponents:
        if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
            continueRoutine = True
            break  # at least one component has not yet finished
    
    # refresh the screen
    if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
        win.flip()

# -------Ending Routine "complete"-------
for thisComponent in completeComponents:
    if hasattr(thisComponent, "setAutoDraw"):
        thisComponent.setAutoDraw(False)
thisExp.addData('thankyouimage.started', thankyouimage.tStartRefresh)
thisExp.addData('thankyouimage.stopped', thankyouimage.tStopRefresh)
print(experimentData)
# the Routine "complete" was not non-slip safe, so reset the non-slip timer
routineTimer.reset()

# Flip one final time so any remaining win.callOnFlip() 
# and win.timeOnFlip() tasks get executed before quitting
win.flip()

# these shouldn't be strictly necessary (should auto-save)
thisExp.saveAsWideText(filename+'.csv', delim='auto')
thisExp.saveAsPickle(filename)
# make sure everything is closed down
thisExp.abort()  # or data files will save again on exit
win.close()
core.quit()
