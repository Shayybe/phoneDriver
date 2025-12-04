#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2025.1.1),
    on December 04, 2025, at 02:39
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

import psychopy
psychopy.useVersion('2025.1.1')


# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
prefs.hardware['audioLib'] = 'ptb'
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (
    NOT_STARTED, STARTED, PLAYING, PAUSED, STOPPED, STOPPING, FINISHED, PRESSED, 
    RELEASED, FOREVER, priority
)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard

# Run 'Before Experiment' code from pyImports
import math
from numpy.random import random, randint, normal, shuffle, uniform
from numpy import sin, cos
import copy

# Run 'Before Experiment' code from JSresourceListInPython

resourceList = [
    {'name': 'conditionsPrac.csv', 'path': 'resources/conditionsPrac.csv'},
    {'name': 'conditions.csv', 'path': 'resources/conditions.csv'},
    {'name': 'rock.png', 'path': 'resources/rock.png'},
    {'name': 'car.png', 'path': 'resources/car.png'},
    {'name': 'phone.png', 'path': 'resources/phone.png'},
    {'name': 'drivingControl.png', 'path': 'resources/drivingControl.png'},
    {'name': 'mixkit-positive-notification-951.wav', 'path': 'resources/mixkit-positive-notification-951.wav'},
    {'name': 'Slide1.JPG', 'path': 'resources/Slide1.JPG'},   
    {'name': 'Slide2.JPG', 'path': 'resources/Slide2.JPG'},   
    {'name': 'Slide3.JPG', 'path': 'resources/Slide3.JPG'},   
    {'name': 'Slide4.JPG', 'path': 'resources/Slide4.JPG'},   
    {'name': 'Slide5.JPG', 'path': 'resources/Slide5.JPG'},      
    {'name': 'Slide6.JPG', 'path': 'resources/Slide6.JPG'},      
]


# Run 'Before Experiment' code from code
#import sys
#def print_to_stderr(*a):
    # Here a is the array holding the objects
    # passed as the argument of the function
 #   print(*a, file = sys.stderr)
 
frameTolerance = 0.001  # how close to onset before 'same' frame
steerX =  0.35
steerY = -0.35
steerSz = 0.22

signX = -0.4
signY = 0.42

joyX =  0.30
joyY = -0.42
joyOpacity = 0
steerSection = steerSz/3

carX = 0#xlimMn+xlimMx
carY = -0.40
carWid = 0.05
carLen = 0.1

odometerStr = ""
odometerColour = 'green'
# Run 'Before Experiment' code from code
#import sys
#def print_to_stderr(*a):
    # Here a is the array holding the objects
    # passed as the argument of the function
 #   print(*a, file = sys.stderr)
 
frameTolerance = 0.001  # how close to onset before 'same' frame
steerX =  0.35
steerY = -0.35
steerSz = 0.22

signX = -0.4
signY = 0.42

joyX =  0.30
joyY = -0.42
joyOpacity = 0
steerSection = steerSz/3

carX = 0#xlimMn+xlimMx
carY = -0.40
carWid = 0.05
carLen = 0.1

odometerStr = ""
odometerColour = 'green'
# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2025.1.1'
expName = 'drivingStudy'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    '': '',
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'expVersion|hid': expVersion,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = False
_winSize = [1000, 1000]
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = u'data/%s_%s' % (expName, expInfo['date'])
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='D:\\Abertay University Work\\PSY555\\assignment\\nowWithMusic\\phoneDriver_25_1_1_Alana_lastrun.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('warning')


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=True, allowStencil=False,
            monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='height',
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = [0,0,0]
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'height'
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='Attempting to measure frame rate of screen, please wait...')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    if PILOTING:
        # show a visual indicator if we're in piloting mode
        if prefs.piloting['showPilotingIndicator']:
            win.showPilotingIndicator()
        # always show the mouse in piloting mode
        if prefs.piloting['forceMouseVisible']:
            win.mouseVisible = True
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    ioSession = ioServer = eyetracker = None
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='ptb'
        )
    # create speaker 'blockMusicSnd'
    deviceManager.addDevice(
        deviceName='blockMusicSnd',
        deviceClass='psychopy.hardware.speaker.SpeakerDevice',
        index='-1',
        resample='True',
        latencyClass=1,
    )
    if deviceManager.getDevice('trialKeyPress') is None:
        # initialise trialKeyPress
        trialKeyPress = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='trialKeyPress',
        )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], currentRoutine=None):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    currentRoutine : psychopy.data.Routine
        Current Routine we are in at time of pausing, if any. This object tells PsychoPy what Components to pause/play/dispatch.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    pauseTimer = core.Clock()
    # pause any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='PsychToolbox',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # dispatch messages on response components
        if currentRoutine is not None:
            for comp in currentRoutine.getDispatchComponents():
                comp.device.dispatchMessages()
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='PsychToolbox'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "partInfo" ---
    image_instr1 = visual.ImageStim(
        win=win,
        name='image_instr1', 
        image='Slide1.JPG', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=[1,1],
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=0.0)
    mouse = event.Mouse(win=win)
    x, y = [None, None]
    mouse.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "instructions" ---
    # Run 'Begin Experiment' code from stimuliSetup
    # stroop 0 is text; stroop 1 is colour; stroop 2 is condition
    
    stroopStimuli = [[ 'yellow',   'yellow',   'cong'], 
                     [ 'green', 'green', 'cong'], 
                     [ 'blue',  'blue',  'cong'], 
                     [ 'blue',  'green', 'incong'], 
                     [ 'yellow',   'blue',  'incong'],
                     [ 'green', 'yellow',   'incong']]
                     
    obSizes = [0.05, 0.05]
    
    # create speaker 'blockMusicSnd'
    #deviceManager.addDevice(
    #    deviceName='blockMusicBirds',
    #    deviceClass='psychopy.hardware.speaker.SpeakerDevice',
    #    index='-1',
    #    resample='True',
    #    latencyClass=1,
    #)
    
    #blockMusicBirds.setSound('beethoven.mp3', secs=trialSec, hamming=True)
    
    instructionsImage = visual.ImageStim(
        win=win,
        name='instructionsImage', 
        image='Slide2.JPG', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=(1.0, 1.0),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    # Run 'Begin Experiment' code from mousecode
    
    mouseClicks = event.Mouse(win=win)
    mouseClicks.mouseClock = core.Clock()
    mouseClicks.clicked_name = []
    
    mouseClicks.tStart = None
    mouseClicks.tStop = None
    mouseClicks.tStartRefresh = None
    mouseClicks.tStopRefresh = None
    if hasattr(mouseClicks, 'status'):
        mouseClicks.status = NOT_STARTED
    
    # --- Initialize components for Routine "preprac" ---
    prePracImage = visual.ImageStim(
        win=win,
        name='prePracImage', 
        image='Slide3.JPG', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=(1.0, 1.0),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    mouseToBeginPrac = event.Mouse(win=win)
    x, y = [None, None]
    mouseToBeginPrac.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "trial" ---
    # Run 'Begin Experiment' code from code
    joyX = -0.30
    joyY = -0.42
    joyOpacity = 0
    xerr=0.0
    steeringimage = visual.ImageStim(
        win=win,
        name='steeringimage', 
        image='drivingControl.png', mask=None, anchor='center',
        ori=0.0, pos=(steerX, steerY), draggable=False, size=(steerSz, steerSz),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    carimage = visual.ImageStim(
        win=win,
        name='carimage', 
        image='car.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], draggable=False, size=1.0,
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-2.0)
    joyLocation = visual.ShapeStim(
        win=win, name='joyLocation',
        size=(0.01, 0.01), vertices='circle',
        ori=0.0, pos=[0,0], draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='red', fillColor='red',
        opacity=1.0, depth=-3.0, interpolate=True)
    odometerText = visual.TextStim(win=win, name='odometerText',
        text='',
        font='Open Sans',
        pos=(-0.4, +0.35), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    redcircle = visual.ShapeStim(
        win=win, name='redcircle',
        size=(0.09, 0.09), vertices='circle',
        ori=0.0, pos=(signX, signY), draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='red', fillColor='red',
        opacity=None, depth=-5.0, interpolate=True)
    whitecircle = visual.ShapeStim(
        win=win, name='whitecircle',
        size=(0.07, 0.07), vertices='circle',
        ori=0.0, pos=(signX, signY), draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='white', fillColor='white',
        opacity=None, depth=-6.0, interpolate=True)
    speedlimittext = visual.TextStim(win=win, name='speedlimittext',
        text='',
        font='Open Sans',
        pos=[0,0], draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='black', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-7.0);
    phoneImage = visual.ImageStim(
        win=win,
        name='phoneImage', 
        image='phone.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], draggable=False, size=1.0,
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    greenRect = visual.Rect(
        win=win, name='greenRect',
        width=[1.0, 1.0][0], height=[1.0, 1.0][1],
        ori=0.0, pos=[0,0], draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='green', fillColor='green',
        opacity=None, depth=-9.0, interpolate=True)
    yellowRect = visual.Rect(
        win=win, name='yellowRect',
        width=[1.0, 1.0][0], height=[1.0, 1.0][1],
        ori=0.0, pos=[0,0], draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='yellow', fillColor='yellow',
        opacity=None, depth=-10.0, interpolate=True)
    blueRect = visual.Rect(
        win=win, name='blueRect',
        width=[1.0, 1.0][0], height=[1.0, 1.0][1],
        ori=0.0, pos=[0,0], draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='blue', fillColor='blue',
        opacity=None, depth=-11.0, interpolate=True)
    stroopStringStim = visual.TextStim(win=win, name='stroopStringStim',
        text='',
        font='Open Sans',
        pos=[0,0], draggable=False, height=0.04, wrapWidth=None, ori=1.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-12.0);
    blockMusicSnd = sound.Sound(
        'A', 
        secs=-1, 
        stereo=True, 
        hamming=True, 
        speaker='blockMusicSnd',    name='blockMusicSnd'
    )
    blockMusicSnd.setVolume(1.0)
    trialKeyPress = keyboard.Keyboard(deviceName='trialKeyPress')
    
    # --- Initialize components for Routine "premain" ---
    preMainImage = visual.ImageStim(
        win=win,
        name='preMainImage', 
        image='Slide4.JPG', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=(1.0, 1.0),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    preMainMouse = event.Mouse(win=win)
    x, y = [None, None]
    preMainMouse.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "trial" ---
    # Run 'Begin Experiment' code from code
    joyX = -0.30
    joyY = -0.42
    joyOpacity = 0
    xerr=0.0
    steeringimage = visual.ImageStim(
        win=win,
        name='steeringimage', 
        image='drivingControl.png', mask=None, anchor='center',
        ori=0.0, pos=(steerX, steerY), draggable=False, size=(steerSz, steerSz),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    carimage = visual.ImageStim(
        win=win,
        name='carimage', 
        image='car.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], draggable=False, size=1.0,
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-2.0)
    joyLocation = visual.ShapeStim(
        win=win, name='joyLocation',
        size=(0.01, 0.01), vertices='circle',
        ori=0.0, pos=[0,0], draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='red', fillColor='red',
        opacity=1.0, depth=-3.0, interpolate=True)
    odometerText = visual.TextStim(win=win, name='odometerText',
        text='',
        font='Open Sans',
        pos=(-0.4, +0.35), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    redcircle = visual.ShapeStim(
        win=win, name='redcircle',
        size=(0.09, 0.09), vertices='circle',
        ori=0.0, pos=(signX, signY), draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='red', fillColor='red',
        opacity=None, depth=-5.0, interpolate=True)
    whitecircle = visual.ShapeStim(
        win=win, name='whitecircle',
        size=(0.07, 0.07), vertices='circle',
        ori=0.0, pos=(signX, signY), draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='white', fillColor='white',
        opacity=None, depth=-6.0, interpolate=True)
    speedlimittext = visual.TextStim(win=win, name='speedlimittext',
        text='',
        font='Open Sans',
        pos=[0,0], draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='black', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-7.0);
    phoneImage = visual.ImageStim(
        win=win,
        name='phoneImage', 
        image='phone.png', mask=None, anchor='center',
        ori=0.0, pos=[0,0], draggable=False, size=1.0,
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    greenRect = visual.Rect(
        win=win, name='greenRect',
        width=[1.0, 1.0][0], height=[1.0, 1.0][1],
        ori=0.0, pos=[0,0], draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='green', fillColor='green',
        opacity=None, depth=-9.0, interpolate=True)
    yellowRect = visual.Rect(
        win=win, name='yellowRect',
        width=[1.0, 1.0][0], height=[1.0, 1.0][1],
        ori=0.0, pos=[0,0], draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='yellow', fillColor='yellow',
        opacity=None, depth=-10.0, interpolate=True)
    blueRect = visual.Rect(
        win=win, name='blueRect',
        width=[1.0, 1.0][0], height=[1.0, 1.0][1],
        ori=0.0, pos=[0,0], draggable=False, anchor='center',
        lineWidth=1.0,
        colorSpace='rgb', lineColor='blue', fillColor='blue',
        opacity=None, depth=-11.0, interpolate=True)
    stroopStringStim = visual.TextStim(win=win, name='stroopStringStim',
        text='',
        font='Open Sans',
        pos=[0,0], draggable=False, height=0.04, wrapWidth=None, ori=1.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-12.0);
    blockMusicSnd = sound.Sound(
        'A', 
        secs=-1, 
        stereo=True, 
        hamming=True, 
        speaker='blockMusicSnd',    name='blockMusicSnd'
    )
    blockMusicSnd.setVolume(1.0)
    trialKeyPress = keyboard.Keyboard(deviceName='trialKeyPress')
    
    # --- Initialize components for Routine "drivingComplete" ---
    drivingcompleteimage = visual.ImageStim(
        win=win,
        name='drivingcompleteimage', 
        image='Slide5.JPG', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=(1.0, 1.0),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=0.0)
    drivingcompleteclick = event.Mouse(win=win)
    x, y = [None, None]
    drivingcompleteclick.mouseClock = core.Clock()
    
    # --- Initialize components for Routine "complete" ---
    thankyouimage = visual.ImageStim(
        win=win,
        name='thankyouimage', 
        image='Slide6.JPG', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=(0.95, 0.95),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=0.0)
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "partInfo" ---
    # create an object to store info about Routine partInfo
    partInfo = data.Routine(
        name='partInfo',
        components=[image_instr1, mouse],
    )
    partInfo.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # setup some python lists for storing info about the mouse
    gotValidClick = False  # until a click is received
    # store start times for partInfo
    partInfo.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    partInfo.tStart = globalClock.getTime(format='float')
    partInfo.status = STARTED
    thisExp.addData('partInfo.started', partInfo.tStart)
    partInfo.maxDuration = None
    # keep track of which components have finished
    partInfoComponents = partInfo.components
    for thisComponent in partInfo.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "partInfo" ---
    partInfo.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *image_instr1* updates
        
        # if image_instr1 is starting this frame...
        if image_instr1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            image_instr1.frameNStart = frameN  # exact frame index
            image_instr1.tStart = t  # local t and not account for scr refresh
            image_instr1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(image_instr1, 'tStartRefresh')  # time at next scr refresh
            # update status
            image_instr1.status = STARTED
            image_instr1.setAutoDraw(True)
        
        # if image_instr1 is active this frame...
        if image_instr1.status == STARTED:
            # update params
            pass
        # *mouse* updates
        
        # if mouse is starting this frame...
        if mouse.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            mouse.frameNStart = frameN  # exact frame index
            mouse.tStart = t  # local t and not account for scr refresh
            mouse.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(mouse, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.addData('mouse.started', t)
            # update status
            mouse.status = STARTED
            mouse.mouseClock.reset()
            prevButtonState = mouse.getPressed()  # if button is down already this ISN'T a new click
        if mouse.status == STARTED:  # only update if started and not finished!
            buttons = mouse.getPressed()
            if buttons != prevButtonState:  # button state changed?
                prevButtonState = buttons
                if sum(buttons) > 0:  # state changed to a new click
                    pass
                    continueRoutine = False  # end routine on response        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=partInfo,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            partInfo.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in partInfo.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "partInfo" ---
    for thisComponent in partInfo.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for partInfo
    partInfo.tStop = globalClock.getTime(format='float')
    partInfo.tStopRefresh = tThisFlipGlobal
    thisExp.addData('partInfo.stopped', partInfo.tStop)
    # store data for thisExp (ExperimentHandler)
    thisExp.nextEntry()
    # the Routine "partInfo" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "instructions" ---
    # create an object to store info about Routine instructions
    instructions = data.Routine(
        name='instructions',
        components=[instructionsImage],
    )
    instructions.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for instructions
    instructions.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instructions.tStart = globalClock.getTime(format='float')
    instructions.status = STARTED
    thisExp.addData('instructions.started', instructions.tStart)
    instructions.maxDuration = None
    # keep track of which components have finished
    instructionsComponents = instructions.components
    for thisComponent in instructions.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "instructions" ---
    instructions.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *instructionsImage* updates
        
        # if instructionsImage is starting this frame...
        if instructionsImage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instructionsImage.frameNStart = frameN  # exact frame index
            instructionsImage.tStart = t  # local t and not account for scr refresh
            instructionsImage.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instructionsImage, 'tStartRefresh')  # time at next scr refresh
            # update status
            instructionsImage.status = STARTED
            instructionsImage.setAutoDraw(True)
        
        # if instructionsImage is active this frame...
        if instructionsImage.status == STARTED:
            # update params
            pass
        # Run 'Each Frame' code from mousecode
        buttons = mouseClicks.getPressed()
        if sum(buttons) > 0:  # state changed to a new click
            continueRoutine = False
                
        
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=instructions,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            instructions.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in instructions.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instructions" ---
    for thisComponent in instructions.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instructions
    instructions.tStop = globalClock.getTime(format='float')
    instructions.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instructions.stopped', instructions.tStop)
    thisExp.nextEntry()
    # the Routine "instructions" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "preprac" ---
    # create an object to store info about Routine preprac
    preprac = data.Routine(
        name='preprac',
        components=[prePracImage, mouseToBeginPrac],
    )
    preprac.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_4
    #experimentData = practiceDataSv
    infoEndTxt = "Click Screen To Start A Practice Trial"
    isPractice = True
    firstLoop = True
    
    # setup some python lists for storing info about the mouseToBeginPrac
    gotValidClick = False  # until a click is received
    # store start times for preprac
    preprac.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    preprac.tStart = globalClock.getTime(format='float')
    preprac.status = STARTED
    thisExp.addData('preprac.started', preprac.tStart)
    preprac.maxDuration = None
    # keep track of which components have finished
    prepracComponents = preprac.components
    for thisComponent in preprac.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "preprac" ---
    preprac.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *prePracImage* updates
        
        # if prePracImage is starting this frame...
        if prePracImage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prePracImage.frameNStart = frameN  # exact frame index
            prePracImage.tStart = t  # local t and not account for scr refresh
            prePracImage.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prePracImage, 'tStartRefresh')  # time at next scr refresh
            # update status
            prePracImage.status = STARTED
            prePracImage.setAutoDraw(True)
        
        # if prePracImage is active this frame...
        if prePracImage.status == STARTED:
            # update params
            pass
        # *mouseToBeginPrac* updates
        
        # if mouseToBeginPrac is starting this frame...
        if mouseToBeginPrac.status == NOT_STARTED and t >= 2-frameTolerance:
            # keep track of start time/frame for later
            mouseToBeginPrac.frameNStart = frameN  # exact frame index
            mouseToBeginPrac.tStart = t  # local t and not account for scr refresh
            mouseToBeginPrac.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(mouseToBeginPrac, 'tStartRefresh')  # time at next scr refresh
            # update status
            mouseToBeginPrac.status = STARTED
            mouseToBeginPrac.mouseClock.reset()
            prevButtonState = mouseToBeginPrac.getPressed()  # if button is down already this ISN'T a new click
        if mouseToBeginPrac.status == STARTED:  # only update if started and not finished!
            buttons = mouseToBeginPrac.getPressed()
            if buttons != prevButtonState:  # button state changed?
                prevButtonState = buttons
                if sum(buttons) > 0:  # state changed to a new click
                    pass
                    continueRoutine = False  # end routine on response        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=preprac,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            preprac.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in preprac.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "preprac" ---
    for thisComponent in preprac.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for preprac
    preprac.tStop = globalClock.getTime(format='float')
    preprac.tStopRefresh = tThisFlipGlobal
    thisExp.addData('preprac.stopped', preprac.tStop)
    # store data for thisExp (ExperimentHandler)
    thisExp.nextEntry()
    # the Routine "preprac" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    pracLoop = data.TrialHandler2(
        name='pracLoop',
        nReps=1.0, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('conditionsPrac.csv'), 
        seed=None, 
    )
    thisExp.addLoop(pracLoop)  # add the loop to the experiment
    thisPracLoop = pracLoop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisPracLoop.rgb)
    if thisPracLoop != None:
        for paramName in thisPracLoop:
            globals()[paramName] = thisPracLoop[paramName]
    
    for thisPracLoop in pracLoop:
        pracLoop.status = STARTED
        if hasattr(thisPracLoop, 'status'):
            thisPracLoop.status = STARTED
        currentLoop = pracLoop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        # abbreviate parameter names if possible (e.g. rgb = thisPracLoop.rgb)
        if thisPracLoop != None:
            for paramName in thisPracLoop:
                globals()[paramName] = thisPracLoop[paramName]
        
        # --- Prepare to start Routine "trial" ---
        # create an object to store info about Routine trial
        trial = data.Routine(
            name='trial',
            components=[steeringimage, carimage, joyLocation, odometerText, redcircle, whitecircle, speedlimittext, phoneImage, greenRect, yellowRect, blueRect, stroopStringStim, blockMusicSnd, trialKeyPress],
        )
        trial.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from code
        
        prevClosestMidY=0
        
        numLeftRocks  = numbolders
        numRightRocks = numbolders
            
        phoneXsz = phoneYsz * 0.611
           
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
        
        
        if firstLoop:
            firstLoop = False
        
            bolderSpeed = 0.001
        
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
        
        
            staticTime = 0 # stationary at beginning
            endRoutineAt = trialSec+staticTime # 1 minute timeout
            responseStartTime = staticTime*0.0
        
        
            #responseStartTime = staticTime+movingTime
            #responseStartTime = 0
        
        
            carX = midRoadsX[-1]
        
            numClicked = 0
            numCorrectClicked = 0
        
            leftObjs= []
            rightObjs= []
        
            #currBugName currBugNameTarg currBugNameDist
        
        # it's a new trial so we should shuffle and enforce a new speed limit.
        
        numSubConds = len(CondBlocks)
        
        #print('len(CondBlocks)');
        #print(len(CondBlocks))
        
        # Create an empty list of length len
        subCondOrda = [None] * numSubConds
        for i in range(len(subCondOrda)):
            subCondOrda[i] = i
        
        shuffle(subCondOrda)
        subCondIndx = 0
        
        #print(subCondOrda)
        #print(subCondIndx)
        #print(subCondOrda[subCondIndx])
        #print(speedLimits)
        
        shuffle(speedLimits[subCondOrda[subCondIndx]])
        
        speedLimitChange = responseStartTime + speedlimitinterval # next speed change
        roadCondChange   = responseStartTime + CondChangeTime# road type change
        
        cond           = CondBlocks[subCondOrda[subCondIndx]]
        xerr           = xerrBlocks[subCondOrda[subCondIndx]]
        
        currSpeeds     = speedLimits[subCondOrda[subCondIndx]]
        
        #print (speedLimits)
        currSpeedLimit = currSpeeds[0]*1
        #print ('currSpeedLimit')
        #print (currSpeedLimit)
        subCondIndx=subCondIndx+1
        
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
        
        
        
        mouseClicks.status = NOT_STARTED
        continueRoutine = True
        trialStartedTime = globalClock.getTime(format='float')
        
        blockSoundVol = (globalClock.getTime(format='float')-trialStartedTime)/blockMusicFadeInSec
        if blockSoundVol > 1:
            blockSoundVol = 1
            
        blockMusicSnd.setVolume(blockSoundVol) 
        
        restartMusicTime = trialStartedTime + musicSec
        
        
        # start with stroop stuff 'off'
        stroopLIVE = False
        stroopTxt = ""
        stroopColour = [195/255, 195/255, 195/255]
        nextStroopTime = stroopInterval
        
        #thisExp.nextEntry()
        
        
        
        
        #if blockSound:
        #    # keep track of start time/frame for later
        #    blockMusicBirds.frameNStart = frameN  # exact frame index
        #    blockMusicBirds.tStart = t  # local t and not account for scr refresh
        #    blockMusicBirds.tStartRefresh = tThisFlipGlobal  # on global time
        #    # add timestamp to datafile
        #    thisExp.addData('blockMusicBirds.started', tThisFlipGlobal)
        #    # update status
        #    blockMusicBirds.status = STARTED
        #    blockMusicBirds.setVolume(1.0)       
        #    blockMusicBirds.play(when=win)  # sync with win flip
        #    blockMusicBirds.setSound(blockMusicFile, secs=trialSec, hamming=True)
        
        carimage.setSize((carWid, carLen))
        speedlimittext.setPos((signX, signY))
        phoneImage.setPos((phoneX, phoneY))
        phoneImage.setSize((phoneXsz, phoneYsz))
        greenRect.setPos((phoneX-(phoneXsz/3.2), phoneY-(phoneYsz/2.3)))
        greenRect.setSize((phoneXsz/3.4, phoneYsz/12))
        yellowRect.setPos((phoneX+(phoneXsz/3.2), phoneY-(phoneYsz/2.3)))
        yellowRect.setSize((phoneXsz/3.4, phoneYsz/12))
        blueRect.setPos((phoneX, phoneY-(phoneYsz/2.3)))
        blueRect.setSize((phoneXsz/3.4, phoneYsz/12))
        stroopStringStim.setOri(0.0)
        blockMusicSnd.setSound(blockMusicFile, secs=trialSec, hamming=True)
        blockMusicSnd.setVolume(1.0, log=False)
        blockMusicSnd.seek(0)
        # create starting attributes for trialKeyPress
        trialKeyPress.keys = []
        trialKeyPress.rt = []
        _trialKeyPress_allKeys = []
        # store start times for trial
        trial.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        trial.tStart = globalClock.getTime(format='float')
        trial.status = STARTED
        thisExp.addData('trial.started', trial.tStart)
        trial.maxDuration = None
        # keep track of which components have finished
        trialComponents = trial.components
        for thisComponent in trial.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "trial" ---
        trial.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisPracLoop, 'status') and thisPracLoop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from code
            from psychopy.hardware.keyboard import Keyboard
            
            # Initialize keyboards
            stroopKb = Keyboard()
            trialKeyPress = Keyboard()
            
            #currBugName currBugNameTarg currBugNameDist
            
            # get current time
            t = globalClock.getTime(format='float')
            tSinceTrial = t-trialStartedTime
            
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            
            for bNum in range(numbolders):
                # target not started so make it visible
                if leftObjs[bNum].status == NOT_STARTED and tSinceTrial >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    leftObjs[bNum].tStart = tSinceTrial  # local t and not account for scr refresh
                    leftObjs[bNum].frameNStart = frameN  # exact frame index
                    leftObjs[bNum].setAutoDraw(True)
                   
                if rightObjs[bNum].status == NOT_STARTED and tSinceTrial >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    rightObjs[bNum].tStart = tSinceTrial  # local t and not account for scr refresh
                    rightObjs[bNum].frameNStart = frameN  # exact frame index
                    rightObjs[bNum].setAutoDraw(True)
            
            
                # should the target be moving, if so calculate movement and apply
                if tSinceTrial>staticTime:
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
            
            
            # Change the speed limit?
            if tSinceTrial>=speedLimitChange:
                shuffle(currSpeeds)
                currSpeedLimit = currSpeeds[0]*1   
            
                # next speed change
                speedLimitChange = tSinceTrial + speedlimitinterval
            
            if tSinceTrial>=roadCondChange:
                subCondIndx=subCondIndx+1
            
                if subCondIndx+1>len(subCondOrda):
                    if len(subCondOrda)>1:
                        currCond = subCondOrda[len(subCondOrda)-1]
                        shuffle(subCondOrda)
                        while currCond==subCondOrda[0]:
                            shuffle(subCondOrda)
                    else:
                        shuffle(subCondOrda)
                    subCondIndx = 0
            
                # update xErr, cond, speedlimit...
                cond           = CondBlocks[subCondOrda[subCondIndx]]
                xerr           = xerrBlocks[subCondOrda[subCondIndx]]
                
                currSpeeds     = speedLimits[subCondOrda[subCondIndx]]
                shuffle(currSpeeds)
                currSpeedLimit = currSpeeds[0]*1    
                
                roadCondChange   = tSinceTrial + CondChangeTime# road type change
            
            
            # ========== CAR CONTROL WITH ARROW KEYS ==========
            # Check if keyboard is started, if not start it
            if trialKeyPress.status == NOT_STARTED and tSinceTrial >= responseStartTime-frameTolerance:
                trialKeyPress.status = STARTED
                trialKeyPress.clock.reset()
            
            # Get currently pressed keys for car control
            if trialKeyPress.status == STARTED:
                keys = trialKeyPress.getKeys(['left','right','up','down'], waitRelease=False)
                
                for key in keys:
                    if key.name == 'left':
                        carX -= 0.02
                    elif key.name == 'right':
                        carX += 0.02
                    elif key.name == 'up':
                        bolderSpeed += 0.002
                    elif key.name == 'down':
                        bolderSpeed -= 0.002
            
                # Clamp speed limits
                if bolderSpeed < 0:
                    bolderSpeed = 0
                if bolderSpeed > maxBoulderSpeed:
                    bolderSpeed = maxBoulderSpeed
            
            
            # ========== MOUSE CONTROL (original functionality) ==========
            responsesDue = mouseClicks.status == NOT_STARTED and tSinceTrial >= responseStartTime-frameTolerance
            
            if responsesDue:
                
                # keep track of start time/frame for later
                mouseClicks.frameNStart = frameN  # exact frame index
                mouseClicks.tStart = tSinceTrial  # local t and not account for scr refresh
                mouseClicks.status = STARTED
                mouseClicks.mouseClock.reset()
                prevButtonState = mouseClicks.getPressed()  # if button is down already this ISN'T a new click
                mouseNotified=True
                
                
            if mouseClicks.status == STARTED:
                 joyOpacity = 0
            
                 buttons = mouseClicks.getPressed()
                 if (buttons != prevButtonState) or True:  # button state changed?
            
                     prevButtonState = buttons
                     if sum(buttons) > 0:  # state changed to a new click
            
                         gotValidClick = False
            
                         try:
                            clickableList = [steeringimage]
                         except:
                            clickableList = [steeringimage]
                        
                         mouseClicks.clicked_name = []
                         for obj in clickableList:
                            if obj.contains(mouseClicks):
                                gotValidClick = True
                                mouseClicks.clicked_name.append(obj.name)  
            
                         if len(mouseClicks.clicked_name)>0:
            
                             if mouseClicks.clicked_name[0]=='steeringimage': # joystick touched
                                
                                mouseXY=mouseClicks.getPos()
            
                                joyX = mouseXY[0]
                                joyY = mouseXY[1]
            
                                joyXdiff = joyX-steerX
                                joyYdiff = joyY-steerY
                                
                                xResp = joyXdiff/(steerSz/2)
                                
                                if abs(joyYdiff) > 0.02:
                                    yResp = joyYdiff/(steerSz/2)
                                else:
                                    yResp = 0
                                
                                joyOpacity = 1
                                bolderSpeed = bolderSpeed + (yResp*carmxaccel)
                                carX = carX + (xResp*steerStep)
            
                         if bolderSpeed<0:
                             bolderSpeed = 0
                             
                         if bolderSpeed>maxBoulderSpeed:
                            bolderSpeed = maxBoulderSpeed
            
            
            # ========== SPEEDOMETER ==========
            metresPerSec = (bolderSpeed*scaleScreenHeight)*(1/frameDur)
            mph = metresPerSec *  2.2369;
            odometerStr = str(int(mph)) + "MPH"
            
            odometerColour = 'green'
            if int(mph) > currSpeedLimit:
                odometerColour = 'red'
            
            # Save data about road position relative to middle of the road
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
                currCarErr = midRoadsX[bestIndx]-carX
                outOfBounds = False
                if currCarErr>roadWidth/2:
                    outOfBounds = True
               
                prevClosestMidY = bestIndx
                thisExp.addData('cond', cond)
                thisExp.addData('xerr', xerr)
                thisExp.addData('currCarX', carX)
                thisExp.addData('leftRock', midRoadsX[bestIndx]-(roadWidth/2))
                thisExp.addData('rightRock',midRoadsX[bestIndx]+(roadWidth/2))
                thisExp.addData('currCarXErr', currCarErr)
                thisExp.addData('outOfBounds',outOfBounds)
                thisExp.addData('trialClock', tSinceTrial)
                thisExp.addData('currMPH', mph)
                thisExp.addData('blockSoundVol', blockSoundVol)
                thisExp.addData('currSpeedLimit',currSpeedLimit)
                thisExp.nextEntry()
            
            
            # ========== STROOP TASK TIMING ==========
            if tSinceTrial >= nextStroopTime and stroopLIVE == False:
                shuffle(stroopStimuli)
                stroopTxt = stroopStimuli[0][0]
                stroopColour = stroopStimuli[0][1]
                stroopCond = stroopStimuli[0][2]
                stroopLIVE = True
                stroopStart = tSinceTrial
            
                if stroopSound:
                    # keep track of start time/frame for later
                    notificationSnd.frameNStart = frameN  # exact frame index
                    notificationSnd.tStart = t  # local t and not account for scr refresh
                    notificationSnd.tStartRefresh = tThisFlipGlobal  # on global time
                    # add timestamp to datafile
                    thisExp.addData('notificationSnd.started', tThisFlipGlobal)
                    # update status
                    notificationSnd.status = STARTED
                    notificationSnd.setVolume(1.0)       
                    notificationSnd.play(when=win)  # sync with win flip
            
                thisExp.addData('stroopStart',  stroopStart)
                thisExp.addData('stroopCond',   stroopCond)
                thisExp.addData('stroopTxt',    stroopTxt)
                thisExp.addData('stroopColour', stroopColour)
                thisExp.addData('cond', cond)
            
            
            # ========== STROOP KEYBOARD HANDLING (G, B, Y keys) ==========
            # Reset all colors to default first
            greenRect.fillColor = 'green'
            yellowRect.fillColor = 'yellow'
            blueRect.fillColor = 'blue'
            
            stroopPressed = False
            stroopChosen = 'none'
            
            # Get ALL currently pressed keys for Stroop
            stroopKeys = stroopKb.getKeys(['g','y','b'], waitRelease=False)
            
            # Highlight buttons based on what's currently pressed
            for key in stroopKeys:
                k = key.name.lower()
                if k == 'g':
                    greenRect.fillColor = 'white'
                    stroopChosen = 'green'
                    stroopPressed = True
                elif k == 'y':
                    yellowRect.fillColor = 'white'
                    stroopChosen = 'yellow'
                    stroopPressed = True
                elif k == 'b':
                    blueRect.fillColor = 'white'
                    stroopChosen = 'blue'
                    stroopPressed = True
            
            # Stroop responses by MOUSE (keeping original functionality)
            if mouseClicks.isPressedIn(greenRect):
                greenRect.fillColor='white'
                stroopChosen = 'green'
                stroopPressed = True
            
            if mouseClicks.isPressedIn(yellowRect):
                yellowRect.fillColor='white'
                stroopChosen = 'yellow'
                stroopPressed = True
            
            if mouseClicks.isPressedIn(blueRect):
                blueRect.fillColor='white'
                stroopChosen = 'blue'
                stroopPressed = True
            
            
            # assess whether the stroop response was correct
            if stroopLIVE and stroopPressed:    
                stroopCorrect = stroopChosen==stroopColour
                stroopTime    = tSinceTrial - nextStroopTime
                
                thisExp.addData('stroopCorrect', stroopCorrect)
                thisExp.addData('stroopTime', stroopTime)
                thisExp.addData('stroopChosen', stroopChosen)
                thisExp.addData('currMPH', mph)
                thisExp.addData('currSpeedLimit',currSpeedLimit)
                thisExp.addData('cond', cond)   
                
                stroopLIVE = False
                stroopTxt = ""
                stroopColour = [195/255, 195/255, 195/255]    
                nextStroopTime = tSinceTrial+stroopInterval
            
            
            # fade-up the block music?
            blockSoundVol = (globalClock.getTime(format='float')-trialStartedTime)/blockMusicFadeInSec
            if blockSoundVol > 1:
                blockSoundVol = 1.0
            blockMusicSnd.setVolume(blockSoundVol) 
            
            # Check if music has ended - end routine to move to next condition row
            if (globalClock.getTime(format='float') >= restartMusicTime):
                continueRoutine = False
            
            
            if tSinceTrial > endRoutineAt:  # abort routine on response
                continueRoutine = False
            
            # *steeringimage* updates
            
            # if steeringimage is starting this frame...
            if steeringimage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                steeringimage.frameNStart = frameN  # exact frame index
                steeringimage.tStart = t  # local t and not account for scr refresh
                steeringimage.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(steeringimage, 'tStartRefresh')  # time at next scr refresh
                # update status
                steeringimage.status = STARTED
                steeringimage.setAutoDraw(True)
            
            # if steeringimage is active this frame...
            if steeringimage.status == STARTED:
                # update params
                pass
            
            # *carimage* updates
            
            # if carimage is starting this frame...
            if carimage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                carimage.frameNStart = frameN  # exact frame index
                carimage.tStart = t  # local t and not account for scr refresh
                carimage.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(carimage, 'tStartRefresh')  # time at next scr refresh
                # update status
                carimage.status = STARTED
                carimage.setAutoDraw(True)
            
            # if carimage is active this frame...
            if carimage.status == STARTED:
                # update params
                carimage.setPos((carX, carY), log=False)
            
            # *joyLocation* updates
            
            # if joyLocation is starting this frame...
            if joyLocation.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                joyLocation.frameNStart = frameN  # exact frame index
                joyLocation.tStart = t  # local t and not account for scr refresh
                joyLocation.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(joyLocation, 'tStartRefresh')  # time at next scr refresh
                # update status
                joyLocation.status = STARTED
                joyLocation.setAutoDraw(True)
            
            # if joyLocation is active this frame...
            if joyLocation.status == STARTED:
                # update params
                joyLocation.setOpacity(joyOpacity, log=False)
                joyLocation.setPos((joyX, joyY), log=False)
            
            # *odometerText* updates
            
            # if odometerText is starting this frame...
            if odometerText.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                odometerText.frameNStart = frameN  # exact frame index
                odometerText.tStart = t  # local t and not account for scr refresh
                odometerText.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(odometerText, 'tStartRefresh')  # time at next scr refresh
                # update status
                odometerText.status = STARTED
                odometerText.setAutoDraw(True)
            
            # if odometerText is active this frame...
            if odometerText.status == STARTED:
                # update params
                odometerText.setColor(odometerColour, colorSpace='rgb', log=False)
                odometerText.setText(odometerStr, log=False)
            
            # *redcircle* updates
            
            # if redcircle is starting this frame...
            if redcircle.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                redcircle.frameNStart = frameN  # exact frame index
                redcircle.tStart = t  # local t and not account for scr refresh
                redcircle.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(redcircle, 'tStartRefresh')  # time at next scr refresh
                # update status
                redcircle.status = STARTED
                redcircle.setAutoDraw(True)
            
            # if redcircle is active this frame...
            if redcircle.status == STARTED:
                # update params
                pass
            
            # *whitecircle* updates
            
            # if whitecircle is starting this frame...
            if whitecircle.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                whitecircle.frameNStart = frameN  # exact frame index
                whitecircle.tStart = t  # local t and not account for scr refresh
                whitecircle.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(whitecircle, 'tStartRefresh')  # time at next scr refresh
                # update status
                whitecircle.status = STARTED
                whitecircle.setAutoDraw(True)
            
            # if whitecircle is active this frame...
            if whitecircle.status == STARTED:
                # update params
                pass
            
            # *speedlimittext* updates
            
            # if speedlimittext is starting this frame...
            if speedlimittext.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                speedlimittext.frameNStart = frameN  # exact frame index
                speedlimittext.tStart = t  # local t and not account for scr refresh
                speedlimittext.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(speedlimittext, 'tStartRefresh')  # time at next scr refresh
                # update status
                speedlimittext.status = STARTED
                speedlimittext.setAutoDraw(True)
            
            # if speedlimittext is active this frame...
            if speedlimittext.status == STARTED:
                # update params
                speedlimittext.setText(currSpeedLimit, log=False)
            
            # *phoneImage* updates
            
            # if phoneImage is starting this frame...
            if phoneImage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                phoneImage.frameNStart = frameN  # exact frame index
                phoneImage.tStart = t  # local t and not account for scr refresh
                phoneImage.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(phoneImage, 'tStartRefresh')  # time at next scr refresh
                # update status
                phoneImage.status = STARTED
                phoneImage.setAutoDraw(True)
            
            # if phoneImage is active this frame...
            if phoneImage.status == STARTED:
                # update params
                pass
            
            # *greenRect* updates
            
            # if greenRect is starting this frame...
            if greenRect.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                greenRect.frameNStart = frameN  # exact frame index
                greenRect.tStart = t  # local t and not account for scr refresh
                greenRect.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(greenRect, 'tStartRefresh')  # time at next scr refresh
                # update status
                greenRect.status = STARTED
                greenRect.setAutoDraw(True)
            
            # if greenRect is active this frame...
            if greenRect.status == STARTED:
                # update params
                pass
            
            # *yellowRect* updates
            
            # if yellowRect is starting this frame...
            if yellowRect.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                yellowRect.frameNStart = frameN  # exact frame index
                yellowRect.tStart = t  # local t and not account for scr refresh
                yellowRect.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(yellowRect, 'tStartRefresh')  # time at next scr refresh
                # update status
                yellowRect.status = STARTED
                yellowRect.setAutoDraw(True)
            
            # if yellowRect is active this frame...
            if yellowRect.status == STARTED:
                # update params
                pass
            
            # *blueRect* updates
            
            # if blueRect is starting this frame...
            if blueRect.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                blueRect.frameNStart = frameN  # exact frame index
                blueRect.tStart = t  # local t and not account for scr refresh
                blueRect.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(blueRect, 'tStartRefresh')  # time at next scr refresh
                # update status
                blueRect.status = STARTED
                blueRect.setAutoDraw(True)
            
            # if blueRect is active this frame...
            if blueRect.status == STARTED:
                # update params
                pass
            
            # *stroopStringStim* updates
            
            # if stroopStringStim is starting this frame...
            if stroopStringStim.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                stroopStringStim.frameNStart = frameN  # exact frame index
                stroopStringStim.tStart = t  # local t and not account for scr refresh
                stroopStringStim.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(stroopStringStim, 'tStartRefresh')  # time at next scr refresh
                # update status
                stroopStringStim.status = STARTED
                stroopStringStim.setAutoDraw(True)
            
            # if stroopStringStim is active this frame...
            if stroopStringStim.status == STARTED:
                # update params
                stroopStringStim.setColor(stroopColour, colorSpace='rgb', log=False)
                stroopStringStim.setPos((phoneX, phoneY), log=False)
                stroopStringStim.setText(stroopTxt, log=False)
            
            # *blockMusicSnd* updates
            
            # if blockMusicSnd is starting this frame...
            if blockMusicSnd.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                blockMusicSnd.frameNStart = frameN  # exact frame index
                blockMusicSnd.tStart = t  # local t and not account for scr refresh
                blockMusicSnd.tStartRefresh = tThisFlipGlobal  # on global time
                # update status
                blockMusicSnd.status = STARTED
                blockMusicSnd.play(when=win)  # sync with win flip
            
            # if blockMusicSnd is stopping this frame...
            if blockMusicSnd.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > blockMusicSnd.tStartRefresh + trialSec-frameTolerance or blockMusicSnd.isFinished:
                    # keep track of stop time/frame for later
                    blockMusicSnd.tStop = t  # not accounting for scr refresh
                    blockMusicSnd.tStopRefresh = tThisFlipGlobal  # on global time
                    blockMusicSnd.frameNStop = frameN  # exact frame index
                    # update status
                    blockMusicSnd.status = FINISHED
                    blockMusicSnd.stop()
            
            # *trialKeyPress* updates
            waitOnFlip = False
            
            # if trialKeyPress is starting this frame...
            if trialKeyPress.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                trialKeyPress.frameNStart = frameN  # exact frame index
                trialKeyPress.tStart = t  # local t and not account for scr refresh
                trialKeyPress.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(trialKeyPress, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'trialKeyPress.started')
                # update status
                trialKeyPress.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(trialKeyPress.clock.reset)  # t=0 on next screen flip
            if trialKeyPress.status == STARTED and not waitOnFlip:
                theseKeys = trialKeyPress.getKeys(keyList=['up','down','left','right','g','y','b'], ignoreKeys=["escape"], waitRelease=False)
                _trialKeyPress_allKeys.extend(theseKeys)
                if len(_trialKeyPress_allKeys):
                    trialKeyPress.keys = _trialKeyPress_allKeys[-1].name  # just the last key pressed
                    trialKeyPress.rt = _trialKeyPress_allKeys[-1].rt
                    trialKeyPress.duration = _trialKeyPress_allKeys[-1].duration
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=trial,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                trial.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in trial.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "trial" ---
        for thisComponent in trial.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for trial
        trial.tStop = globalClock.getTime(format='float')
        trial.tStopRefresh = tThisFlipGlobal
        thisExp.addData('trial.stopped', trial.tStop)
        # Run 'End Routine' code from code
        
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
           
        stroopLIVE = False
        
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
        blockMusicSnd.pause()  # ensure sound has stopped at end of Routine
        # the Routine "trial" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisPracLoop as finished
        if hasattr(thisPracLoop, 'status'):
            thisPracLoop.status = FINISHED
        # if awaiting a pause, pause now
        if pracLoop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            pracLoop.status = STARTED
    # completed 1.0 repeats of 'pracLoop'
    pracLoop.status = FINISHED
    
    
    # --- Prepare to start Routine "premain" ---
    # create an object to store info about Routine premain
    premain = data.Routine(
        name='premain',
        components=[preMainImage, preMainMouse],
    )
    premain.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from code_5
    #experimentData = experimentDataSv
    infoEndTxt = "Click Screen To Start A Trial"
    isPractice = False
    firstLoop = True
    
    # setup some python lists for storing info about the preMainMouse
    gotValidClick = False  # until a click is received
    # store start times for premain
    premain.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    premain.tStart = globalClock.getTime(format='float')
    premain.status = STARTED
    thisExp.addData('premain.started', premain.tStart)
    premain.maxDuration = None
    # keep track of which components have finished
    premainComponents = premain.components
    for thisComponent in premain.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "premain" ---
    premain.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *preMainImage* updates
        
        # if preMainImage is starting this frame...
        if preMainImage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            preMainImage.frameNStart = frameN  # exact frame index
            preMainImage.tStart = t  # local t and not account for scr refresh
            preMainImage.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(preMainImage, 'tStartRefresh')  # time at next scr refresh
            # update status
            preMainImage.status = STARTED
            preMainImage.setAutoDraw(True)
        
        # if preMainImage is active this frame...
        if preMainImage.status == STARTED:
            # update params
            pass
        # *preMainMouse* updates
        
        # if preMainMouse is starting this frame...
        if preMainMouse.status == NOT_STARTED and t >= 2-frameTolerance:
            # keep track of start time/frame for later
            preMainMouse.frameNStart = frameN  # exact frame index
            preMainMouse.tStart = t  # local t and not account for scr refresh
            preMainMouse.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(preMainMouse, 'tStartRefresh')  # time at next scr refresh
            # update status
            preMainMouse.status = STARTED
            preMainMouse.mouseClock.reset()
            prevButtonState = preMainMouse.getPressed()  # if button is down already this ISN'T a new click
        if preMainMouse.status == STARTED:  # only update if started and not finished!
            buttons = preMainMouse.getPressed()
            if buttons != prevButtonState:  # button state changed?
                prevButtonState = buttons
                if sum(buttons) > 0:  # state changed to a new click
                    pass
                    continueRoutine = False  # end routine on response        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=premain,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            premain.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in premain.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "premain" ---
    for thisComponent in premain.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for premain
    premain.tStop = globalClock.getTime(format='float')
    premain.tStopRefresh = tThisFlipGlobal
    thisExp.addData('premain.stopped', premain.tStop)
    # store data for thisExp (ExperimentHandler)
    thisExp.nextEntry()
    # the Routine "premain" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    condLoopMain = data.TrialHandler2(
        name='condLoopMain',
        nReps=1.0, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('conditions.csv'), 
        seed=None, 
    )
    thisExp.addLoop(condLoopMain)  # add the loop to the experiment
    thisCondLoopMain = condLoopMain.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisCondLoopMain.rgb)
    if thisCondLoopMain != None:
        for paramName in thisCondLoopMain:
            globals()[paramName] = thisCondLoopMain[paramName]
    
    for thisCondLoopMain in condLoopMain:
        condLoopMain.status = STARTED
        if hasattr(thisCondLoopMain, 'status'):
            thisCondLoopMain.status = STARTED
        currentLoop = condLoopMain
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        # abbreviate parameter names if possible (e.g. rgb = thisCondLoopMain.rgb)
        if thisCondLoopMain != None:
            for paramName in thisCondLoopMain:
                globals()[paramName] = thisCondLoopMain[paramName]
        
        # --- Prepare to start Routine "trial" ---
        # create an object to store info about Routine trial
        trial = data.Routine(
            name='trial',
            components=[steeringimage, carimage, joyLocation, odometerText, redcircle, whitecircle, speedlimittext, phoneImage, greenRect, yellowRect, blueRect, stroopStringStim, blockMusicSnd, trialKeyPress],
        )
        trial.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from code
        
        prevClosestMidY=0
        
        numLeftRocks  = numbolders
        numRightRocks = numbolders
            
        phoneXsz = phoneYsz * 0.611
           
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
        
        
        if firstLoop:
            firstLoop = False
        
            bolderSpeed = 0.001
        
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
        
        
            staticTime = 0 # stationary at beginning
            endRoutineAt = trialSec+staticTime # 1 minute timeout
            responseStartTime = staticTime*0.0
        
        
            #responseStartTime = staticTime+movingTime
            #responseStartTime = 0
        
        
            carX = midRoadsX[-1]
        
            numClicked = 0
            numCorrectClicked = 0
        
            leftObjs= []
            rightObjs= []
        
            #currBugName currBugNameTarg currBugNameDist
        
        # it's a new trial so we should shuffle and enforce a new speed limit.
        
        numSubConds = len(CondBlocks)
        
        #print('len(CondBlocks)');
        #print(len(CondBlocks))
        
        # Create an empty list of length len
        subCondOrda = [None] * numSubConds
        for i in range(len(subCondOrda)):
            subCondOrda[i] = i
        
        shuffle(subCondOrda)
        subCondIndx = 0
        
        #print(subCondOrda)
        #print(subCondIndx)
        #print(subCondOrda[subCondIndx])
        #print(speedLimits)
        
        shuffle(speedLimits[subCondOrda[subCondIndx]])
        
        speedLimitChange = responseStartTime + speedlimitinterval # next speed change
        roadCondChange   = responseStartTime + CondChangeTime# road type change
        
        cond           = CondBlocks[subCondOrda[subCondIndx]]
        xerr           = xerrBlocks[subCondOrda[subCondIndx]]
        
        currSpeeds     = speedLimits[subCondOrda[subCondIndx]]
        
        #print (speedLimits)
        currSpeedLimit = currSpeeds[0]*1
        #print ('currSpeedLimit')
        #print (currSpeedLimit)
        subCondIndx=subCondIndx+1
        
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
        
        
        
        mouseClicks.status = NOT_STARTED
        continueRoutine = True
        trialStartedTime = globalClock.getTime(format='float')
        
        blockSoundVol = (globalClock.getTime(format='float')-trialStartedTime)/blockMusicFadeInSec
        if blockSoundVol > 1:
            blockSoundVol = 1
            
        blockMusicSnd.setVolume(blockSoundVol) 
        
        restartMusicTime = trialStartedTime + musicSec
        
        
        # start with stroop stuff 'off'
        stroopLIVE = False
        stroopTxt = ""
        stroopColour = [195/255, 195/255, 195/255]
        nextStroopTime = stroopInterval
        
        #thisExp.nextEntry()
        
        
        
        
        #if blockSound:
        #    # keep track of start time/frame for later
        #    blockMusicBirds.frameNStart = frameN  # exact frame index
        #    blockMusicBirds.tStart = t  # local t and not account for scr refresh
        #    blockMusicBirds.tStartRefresh = tThisFlipGlobal  # on global time
        #    # add timestamp to datafile
        #    thisExp.addData('blockMusicBirds.started', tThisFlipGlobal)
        #    # update status
        #    blockMusicBirds.status = STARTED
        #    blockMusicBirds.setVolume(1.0)       
        #    blockMusicBirds.play(when=win)  # sync with win flip
        #    blockMusicBirds.setSound(blockMusicFile, secs=trialSec, hamming=True)
        
        carimage.setSize((carWid, carLen))
        speedlimittext.setPos((signX, signY))
        phoneImage.setPos((phoneX, phoneY))
        phoneImage.setSize((phoneXsz, phoneYsz))
        greenRect.setPos((phoneX-(phoneXsz/3.2), phoneY-(phoneYsz/2.3)))
        greenRect.setSize((phoneXsz/3.4, phoneYsz/12))
        yellowRect.setPos((phoneX+(phoneXsz/3.2), phoneY-(phoneYsz/2.3)))
        yellowRect.setSize((phoneXsz/3.4, phoneYsz/12))
        blueRect.setPos((phoneX, phoneY-(phoneYsz/2.3)))
        blueRect.setSize((phoneXsz/3.4, phoneYsz/12))
        stroopStringStim.setOri(0.0)
        blockMusicSnd.setSound(blockMusicFile, secs=trialSec, hamming=True)
        blockMusicSnd.setVolume(1.0, log=False)
        blockMusicSnd.seek(0)
        # create starting attributes for trialKeyPress
        trialKeyPress.keys = []
        trialKeyPress.rt = []
        _trialKeyPress_allKeys = []
        # store start times for trial
        trial.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        trial.tStart = globalClock.getTime(format='float')
        trial.status = STARTED
        thisExp.addData('trial.started', trial.tStart)
        trial.maxDuration = None
        # keep track of which components have finished
        trialComponents = trial.components
        for thisComponent in trial.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "trial" ---
        trial.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisCondLoopMain, 'status') and thisCondLoopMain.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from code
            from psychopy.hardware.keyboard import Keyboard
            
            # Initialize keyboards
            stroopKb = Keyboard()
            trialKeyPress = Keyboard()
            
            #currBugName currBugNameTarg currBugNameDist
            
            # get current time
            t = globalClock.getTime(format='float')
            tSinceTrial = t-trialStartedTime
            
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            
            for bNum in range(numbolders):
                # target not started so make it visible
                if leftObjs[bNum].status == NOT_STARTED and tSinceTrial >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    leftObjs[bNum].tStart = tSinceTrial  # local t and not account for scr refresh
                    leftObjs[bNum].frameNStart = frameN  # exact frame index
                    leftObjs[bNum].setAutoDraw(True)
                   
                if rightObjs[bNum].status == NOT_STARTED and tSinceTrial >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    rightObjs[bNum].tStart = tSinceTrial  # local t and not account for scr refresh
                    rightObjs[bNum].frameNStart = frameN  # exact frame index
                    rightObjs[bNum].setAutoDraw(True)
            
            
                # should the target be moving, if so calculate movement and apply
                if tSinceTrial>staticTime:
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
            
            
            # Change the speed limit?
            if tSinceTrial>=speedLimitChange:
                shuffle(currSpeeds)
                currSpeedLimit = currSpeeds[0]*1   
            
                # next speed change
                speedLimitChange = tSinceTrial + speedlimitinterval
            
            if tSinceTrial>=roadCondChange:
                subCondIndx=subCondIndx+1
            
                if subCondIndx+1>len(subCondOrda):
                    if len(subCondOrda)>1:
                        currCond = subCondOrda[len(subCondOrda)-1]
                        shuffle(subCondOrda)
                        while currCond==subCondOrda[0]:
                            shuffle(subCondOrda)
                    else:
                        shuffle(subCondOrda)
                    subCondIndx = 0
            
                # update xErr, cond, speedlimit...
                cond           = CondBlocks[subCondOrda[subCondIndx]]
                xerr           = xerrBlocks[subCondOrda[subCondIndx]]
                
                currSpeeds     = speedLimits[subCondOrda[subCondIndx]]
                shuffle(currSpeeds)
                currSpeedLimit = currSpeeds[0]*1    
                
                roadCondChange   = tSinceTrial + CondChangeTime# road type change
            
            
            # ========== CAR CONTROL WITH ARROW KEYS ==========
            # Check if keyboard is started, if not start it
            if trialKeyPress.status == NOT_STARTED and tSinceTrial >= responseStartTime-frameTolerance:
                trialKeyPress.status = STARTED
                trialKeyPress.clock.reset()
            
            # Get currently pressed keys for car control
            if trialKeyPress.status == STARTED:
                keys = trialKeyPress.getKeys(['left','right','up','down'], waitRelease=False)
                
                for key in keys:
                    if key.name == 'left':
                        carX -= 0.02
                    elif key.name == 'right':
                        carX += 0.02
                    elif key.name == 'up':
                        bolderSpeed += 0.002
                    elif key.name == 'down':
                        bolderSpeed -= 0.002
            
                # Clamp speed limits
                if bolderSpeed < 0:
                    bolderSpeed = 0
                if bolderSpeed > maxBoulderSpeed:
                    bolderSpeed = maxBoulderSpeed
            
            
            # ========== MOUSE CONTROL (original functionality) ==========
            responsesDue = mouseClicks.status == NOT_STARTED and tSinceTrial >= responseStartTime-frameTolerance
            
            if responsesDue:
                
                # keep track of start time/frame for later
                mouseClicks.frameNStart = frameN  # exact frame index
                mouseClicks.tStart = tSinceTrial  # local t and not account for scr refresh
                mouseClicks.status = STARTED
                mouseClicks.mouseClock.reset()
                prevButtonState = mouseClicks.getPressed()  # if button is down already this ISN'T a new click
                mouseNotified=True
                
                
            if mouseClicks.status == STARTED:
                 joyOpacity = 0
            
                 buttons = mouseClicks.getPressed()
                 if (buttons != prevButtonState) or True:  # button state changed?
            
                     prevButtonState = buttons
                     if sum(buttons) > 0:  # state changed to a new click
            
                         gotValidClick = False
            
                         try:
                            clickableList = [steeringimage]
                         except:
                            clickableList = [steeringimage]
                        
                         mouseClicks.clicked_name = []
                         for obj in clickableList:
                            if obj.contains(mouseClicks):
                                gotValidClick = True
                                mouseClicks.clicked_name.append(obj.name)  
            
                         if len(mouseClicks.clicked_name)>0:
            
                             if mouseClicks.clicked_name[0]=='steeringimage': # joystick touched
                                
                                mouseXY=mouseClicks.getPos()
            
                                joyX = mouseXY[0]
                                joyY = mouseXY[1]
            
                                joyXdiff = joyX-steerX
                                joyYdiff = joyY-steerY
                                
                                xResp = joyXdiff/(steerSz/2)
                                
                                if abs(joyYdiff) > 0.02:
                                    yResp = joyYdiff/(steerSz/2)
                                else:
                                    yResp = 0
                                
                                joyOpacity = 1
                                bolderSpeed = bolderSpeed + (yResp*carmxaccel)
                                carX = carX + (xResp*steerStep)
            
                         if bolderSpeed<0:
                             bolderSpeed = 0
                             
                         if bolderSpeed>maxBoulderSpeed:
                            bolderSpeed = maxBoulderSpeed
            
            
            # ========== SPEEDOMETER ==========
            metresPerSec = (bolderSpeed*scaleScreenHeight)*(1/frameDur)
            mph = metresPerSec *  2.2369;
            odometerStr = str(int(mph)) + "MPH"
            
            odometerColour = 'green'
            if int(mph) > currSpeedLimit:
                odometerColour = 'red'
            
            # Save data about road position relative to middle of the road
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
                currCarErr = midRoadsX[bestIndx]-carX
                outOfBounds = False
                if currCarErr>roadWidth/2:
                    outOfBounds = True
               
                prevClosestMidY = bestIndx
                thisExp.addData('cond', cond)
                thisExp.addData('xerr', xerr)
                thisExp.addData('currCarX', carX)
                thisExp.addData('leftRock', midRoadsX[bestIndx]-(roadWidth/2))
                thisExp.addData('rightRock',midRoadsX[bestIndx]+(roadWidth/2))
                thisExp.addData('currCarXErr', currCarErr)
                thisExp.addData('outOfBounds',outOfBounds)
                thisExp.addData('trialClock', tSinceTrial)
                thisExp.addData('currMPH', mph)
                thisExp.addData('blockSoundVol', blockSoundVol)
                thisExp.addData('currSpeedLimit',currSpeedLimit)
                thisExp.nextEntry()
            
            
            # ========== STROOP TASK TIMING ==========
            if tSinceTrial >= nextStroopTime and stroopLIVE == False:
                shuffle(stroopStimuli)
                stroopTxt = stroopStimuli[0][0]
                stroopColour = stroopStimuli[0][1]
                stroopCond = stroopStimuli[0][2]
                stroopLIVE = True
                stroopStart = tSinceTrial
            
                if stroopSound:
                    # keep track of start time/frame for later
                    notificationSnd.frameNStart = frameN  # exact frame index
                    notificationSnd.tStart = t  # local t and not account for scr refresh
                    notificationSnd.tStartRefresh = tThisFlipGlobal  # on global time
                    # add timestamp to datafile
                    thisExp.addData('notificationSnd.started', tThisFlipGlobal)
                    # update status
                    notificationSnd.status = STARTED
                    notificationSnd.setVolume(1.0)       
                    notificationSnd.play(when=win)  # sync with win flip
            
                thisExp.addData('stroopStart',  stroopStart)
                thisExp.addData('stroopCond',   stroopCond)
                thisExp.addData('stroopTxt',    stroopTxt)
                thisExp.addData('stroopColour', stroopColour)
                thisExp.addData('cond', cond)
            
            
            # ========== STROOP KEYBOARD HANDLING (G, B, Y keys) ==========
            # Reset all colors to default first
            greenRect.fillColor = 'green'
            yellowRect.fillColor = 'yellow'
            blueRect.fillColor = 'blue'
            
            stroopPressed = False
            stroopChosen = 'none'
            
            # Get ALL currently pressed keys for Stroop
            stroopKeys = stroopKb.getKeys(['g','y','b'], waitRelease=False)
            
            # Highlight buttons based on what's currently pressed
            for key in stroopKeys:
                k = key.name.lower()
                if k == 'g':
                    greenRect.fillColor = 'white'
                    stroopChosen = 'green'
                    stroopPressed = True
                elif k == 'y':
                    yellowRect.fillColor = 'white'
                    stroopChosen = 'yellow'
                    stroopPressed = True
                elif k == 'b':
                    blueRect.fillColor = 'white'
                    stroopChosen = 'blue'
                    stroopPressed = True
            
            # Stroop responses by MOUSE (keeping original functionality)
            if mouseClicks.isPressedIn(greenRect):
                greenRect.fillColor='white'
                stroopChosen = 'green'
                stroopPressed = True
            
            if mouseClicks.isPressedIn(yellowRect):
                yellowRect.fillColor='white'
                stroopChosen = 'yellow'
                stroopPressed = True
            
            if mouseClicks.isPressedIn(blueRect):
                blueRect.fillColor='white'
                stroopChosen = 'blue'
                stroopPressed = True
            
            
            # assess whether the stroop response was correct
            if stroopLIVE and stroopPressed:    
                stroopCorrect = stroopChosen==stroopColour
                stroopTime    = tSinceTrial - nextStroopTime
                
                thisExp.addData('stroopCorrect', stroopCorrect)
                thisExp.addData('stroopTime', stroopTime)
                thisExp.addData('stroopChosen', stroopChosen)
                thisExp.addData('currMPH', mph)
                thisExp.addData('currSpeedLimit',currSpeedLimit)
                thisExp.addData('cond', cond)   
                
                stroopLIVE = False
                stroopTxt = ""
                stroopColour = [195/255, 195/255, 195/255]    
                nextStroopTime = tSinceTrial+stroopInterval
            
            
            # fade-up the block music?
            blockSoundVol = (globalClock.getTime(format='float')-trialStartedTime)/blockMusicFadeInSec
            if blockSoundVol > 1:
                blockSoundVol = 1.0
            blockMusicSnd.setVolume(blockSoundVol) 
            
            # Check if music has ended - end routine to move to next condition row
            if (globalClock.getTime(format='float') >= restartMusicTime):
                continueRoutine = False
            
            
            if tSinceTrial > endRoutineAt:  # abort routine on response
                continueRoutine = False
            
            # *steeringimage* updates
            
            # if steeringimage is starting this frame...
            if steeringimage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                steeringimage.frameNStart = frameN  # exact frame index
                steeringimage.tStart = t  # local t and not account for scr refresh
                steeringimage.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(steeringimage, 'tStartRefresh')  # time at next scr refresh
                # update status
                steeringimage.status = STARTED
                steeringimage.setAutoDraw(True)
            
            # if steeringimage is active this frame...
            if steeringimage.status == STARTED:
                # update params
                pass
            
            # *carimage* updates
            
            # if carimage is starting this frame...
            if carimage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                carimage.frameNStart = frameN  # exact frame index
                carimage.tStart = t  # local t and not account for scr refresh
                carimage.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(carimage, 'tStartRefresh')  # time at next scr refresh
                # update status
                carimage.status = STARTED
                carimage.setAutoDraw(True)
            
            # if carimage is active this frame...
            if carimage.status == STARTED:
                # update params
                carimage.setPos((carX, carY), log=False)
            
            # *joyLocation* updates
            
            # if joyLocation is starting this frame...
            if joyLocation.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                joyLocation.frameNStart = frameN  # exact frame index
                joyLocation.tStart = t  # local t and not account for scr refresh
                joyLocation.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(joyLocation, 'tStartRefresh')  # time at next scr refresh
                # update status
                joyLocation.status = STARTED
                joyLocation.setAutoDraw(True)
            
            # if joyLocation is active this frame...
            if joyLocation.status == STARTED:
                # update params
                joyLocation.setOpacity(joyOpacity, log=False)
                joyLocation.setPos((joyX, joyY), log=False)
            
            # *odometerText* updates
            
            # if odometerText is starting this frame...
            if odometerText.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                odometerText.frameNStart = frameN  # exact frame index
                odometerText.tStart = t  # local t and not account for scr refresh
                odometerText.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(odometerText, 'tStartRefresh')  # time at next scr refresh
                # update status
                odometerText.status = STARTED
                odometerText.setAutoDraw(True)
            
            # if odometerText is active this frame...
            if odometerText.status == STARTED:
                # update params
                odometerText.setColor(odometerColour, colorSpace='rgb', log=False)
                odometerText.setText(odometerStr, log=False)
            
            # *redcircle* updates
            
            # if redcircle is starting this frame...
            if redcircle.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                redcircle.frameNStart = frameN  # exact frame index
                redcircle.tStart = t  # local t and not account for scr refresh
                redcircle.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(redcircle, 'tStartRefresh')  # time at next scr refresh
                # update status
                redcircle.status = STARTED
                redcircle.setAutoDraw(True)
            
            # if redcircle is active this frame...
            if redcircle.status == STARTED:
                # update params
                pass
            
            # *whitecircle* updates
            
            # if whitecircle is starting this frame...
            if whitecircle.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                whitecircle.frameNStart = frameN  # exact frame index
                whitecircle.tStart = t  # local t and not account for scr refresh
                whitecircle.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(whitecircle, 'tStartRefresh')  # time at next scr refresh
                # update status
                whitecircle.status = STARTED
                whitecircle.setAutoDraw(True)
            
            # if whitecircle is active this frame...
            if whitecircle.status == STARTED:
                # update params
                pass
            
            # *speedlimittext* updates
            
            # if speedlimittext is starting this frame...
            if speedlimittext.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                speedlimittext.frameNStart = frameN  # exact frame index
                speedlimittext.tStart = t  # local t and not account for scr refresh
                speedlimittext.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(speedlimittext, 'tStartRefresh')  # time at next scr refresh
                # update status
                speedlimittext.status = STARTED
                speedlimittext.setAutoDraw(True)
            
            # if speedlimittext is active this frame...
            if speedlimittext.status == STARTED:
                # update params
                speedlimittext.setText(currSpeedLimit, log=False)
            
            # *phoneImage* updates
            
            # if phoneImage is starting this frame...
            if phoneImage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                phoneImage.frameNStart = frameN  # exact frame index
                phoneImage.tStart = t  # local t and not account for scr refresh
                phoneImage.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(phoneImage, 'tStartRefresh')  # time at next scr refresh
                # update status
                phoneImage.status = STARTED
                phoneImage.setAutoDraw(True)
            
            # if phoneImage is active this frame...
            if phoneImage.status == STARTED:
                # update params
                pass
            
            # *greenRect* updates
            
            # if greenRect is starting this frame...
            if greenRect.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                greenRect.frameNStart = frameN  # exact frame index
                greenRect.tStart = t  # local t and not account for scr refresh
                greenRect.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(greenRect, 'tStartRefresh')  # time at next scr refresh
                # update status
                greenRect.status = STARTED
                greenRect.setAutoDraw(True)
            
            # if greenRect is active this frame...
            if greenRect.status == STARTED:
                # update params
                pass
            
            # *yellowRect* updates
            
            # if yellowRect is starting this frame...
            if yellowRect.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                yellowRect.frameNStart = frameN  # exact frame index
                yellowRect.tStart = t  # local t and not account for scr refresh
                yellowRect.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(yellowRect, 'tStartRefresh')  # time at next scr refresh
                # update status
                yellowRect.status = STARTED
                yellowRect.setAutoDraw(True)
            
            # if yellowRect is active this frame...
            if yellowRect.status == STARTED:
                # update params
                pass
            
            # *blueRect* updates
            
            # if blueRect is starting this frame...
            if blueRect.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                blueRect.frameNStart = frameN  # exact frame index
                blueRect.tStart = t  # local t and not account for scr refresh
                blueRect.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(blueRect, 'tStartRefresh')  # time at next scr refresh
                # update status
                blueRect.status = STARTED
                blueRect.setAutoDraw(True)
            
            # if blueRect is active this frame...
            if blueRect.status == STARTED:
                # update params
                pass
            
            # *stroopStringStim* updates
            
            # if stroopStringStim is starting this frame...
            if stroopStringStim.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                stroopStringStim.frameNStart = frameN  # exact frame index
                stroopStringStim.tStart = t  # local t and not account for scr refresh
                stroopStringStim.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(stroopStringStim, 'tStartRefresh')  # time at next scr refresh
                # update status
                stroopStringStim.status = STARTED
                stroopStringStim.setAutoDraw(True)
            
            # if stroopStringStim is active this frame...
            if stroopStringStim.status == STARTED:
                # update params
                stroopStringStim.setColor(stroopColour, colorSpace='rgb', log=False)
                stroopStringStim.setPos((phoneX, phoneY), log=False)
                stroopStringStim.setText(stroopTxt, log=False)
            
            # *blockMusicSnd* updates
            
            # if blockMusicSnd is starting this frame...
            if blockMusicSnd.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                blockMusicSnd.frameNStart = frameN  # exact frame index
                blockMusicSnd.tStart = t  # local t and not account for scr refresh
                blockMusicSnd.tStartRefresh = tThisFlipGlobal  # on global time
                # update status
                blockMusicSnd.status = STARTED
                blockMusicSnd.play(when=win)  # sync with win flip
            
            # if blockMusicSnd is stopping this frame...
            if blockMusicSnd.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > blockMusicSnd.tStartRefresh + trialSec-frameTolerance or blockMusicSnd.isFinished:
                    # keep track of stop time/frame for later
                    blockMusicSnd.tStop = t  # not accounting for scr refresh
                    blockMusicSnd.tStopRefresh = tThisFlipGlobal  # on global time
                    blockMusicSnd.frameNStop = frameN  # exact frame index
                    # update status
                    blockMusicSnd.status = FINISHED
                    blockMusicSnd.stop()
            
            # *trialKeyPress* updates
            waitOnFlip = False
            
            # if trialKeyPress is starting this frame...
            if trialKeyPress.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                trialKeyPress.frameNStart = frameN  # exact frame index
                trialKeyPress.tStart = t  # local t and not account for scr refresh
                trialKeyPress.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(trialKeyPress, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'trialKeyPress.started')
                # update status
                trialKeyPress.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(trialKeyPress.clock.reset)  # t=0 on next screen flip
            if trialKeyPress.status == STARTED and not waitOnFlip:
                theseKeys = trialKeyPress.getKeys(keyList=['up','down','left','right','g','y','b'], ignoreKeys=["escape"], waitRelease=False)
                _trialKeyPress_allKeys.extend(theseKeys)
                if len(_trialKeyPress_allKeys):
                    trialKeyPress.keys = _trialKeyPress_allKeys[-1].name  # just the last key pressed
                    trialKeyPress.rt = _trialKeyPress_allKeys[-1].rt
                    trialKeyPress.duration = _trialKeyPress_allKeys[-1].duration
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=trial,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                trial.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in trial.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "trial" ---
        for thisComponent in trial.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for trial
        trial.tStop = globalClock.getTime(format='float')
        trial.tStopRefresh = tThisFlipGlobal
        thisExp.addData('trial.stopped', trial.tStop)
        # Run 'End Routine' code from code
        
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
           
        stroopLIVE = False
        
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
        blockMusicSnd.pause()  # ensure sound has stopped at end of Routine
        # the Routine "trial" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisCondLoopMain as finished
        if hasattr(thisCondLoopMain, 'status'):
            thisCondLoopMain.status = FINISHED
        # if awaiting a pause, pause now
        if condLoopMain.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            condLoopMain.status = STARTED
    # completed 1.0 repeats of 'condLoopMain'
    condLoopMain.status = FINISHED
    
    
    # --- Prepare to start Routine "drivingComplete" ---
    # create an object to store info about Routine drivingComplete
    drivingComplete = data.Routine(
        name='drivingComplete',
        components=[drivingcompleteimage, drivingcompleteclick],
    )
    drivingComplete.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # setup some python lists for storing info about the drivingcompleteclick
    drivingcompleteclick.x = []
    drivingcompleteclick.y = []
    drivingcompleteclick.leftButton = []
    drivingcompleteclick.midButton = []
    drivingcompleteclick.rightButton = []
    drivingcompleteclick.time = []
    gotValidClick = False  # until a click is received
    # store start times for drivingComplete
    drivingComplete.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    drivingComplete.tStart = globalClock.getTime(format='float')
    drivingComplete.status = STARTED
    thisExp.addData('drivingComplete.started', drivingComplete.tStart)
    drivingComplete.maxDuration = None
    # keep track of which components have finished
    drivingCompleteComponents = drivingComplete.components
    for thisComponent in drivingComplete.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "drivingComplete" ---
    drivingComplete.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *drivingcompleteimage* updates
        
        # if drivingcompleteimage is starting this frame...
        if drivingcompleteimage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            drivingcompleteimage.frameNStart = frameN  # exact frame index
            drivingcompleteimage.tStart = t  # local t and not account for scr refresh
            drivingcompleteimage.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(drivingcompleteimage, 'tStartRefresh')  # time at next scr refresh
            # update status
            drivingcompleteimage.status = STARTED
            drivingcompleteimage.setAutoDraw(True)
        
        # if drivingcompleteimage is active this frame...
        if drivingcompleteimage.status == STARTED:
            # update params
            pass
        # *drivingcompleteclick* updates
        
        # if drivingcompleteclick is starting this frame...
        if drivingcompleteclick.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            drivingcompleteclick.frameNStart = frameN  # exact frame index
            drivingcompleteclick.tStart = t  # local t and not account for scr refresh
            drivingcompleteclick.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(drivingcompleteclick, 'tStartRefresh')  # time at next scr refresh
            # update status
            drivingcompleteclick.status = STARTED
            drivingcompleteclick.mouseClock.reset()
            prevButtonState = drivingcompleteclick.getPressed()  # if button is down already this ISN'T a new click
        if drivingcompleteclick.status == STARTED:  # only update if started and not finished!
            buttons = drivingcompleteclick.getPressed()
            if buttons != prevButtonState:  # button state changed?
                prevButtonState = buttons
                if sum(buttons) > 0:  # state changed to a new click
                    pass
                    x, y = drivingcompleteclick.getPos()
                    drivingcompleteclick.x.append(x)
                    drivingcompleteclick.y.append(y)
                    buttons = drivingcompleteclick.getPressed()
                    drivingcompleteclick.leftButton.append(buttons[0])
                    drivingcompleteclick.midButton.append(buttons[1])
                    drivingcompleteclick.rightButton.append(buttons[2])
                    drivingcompleteclick.time.append(drivingcompleteclick.mouseClock.getTime())
                    
                    continueRoutine = False  # end routine on response
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=drivingComplete,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            drivingComplete.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in drivingComplete.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "drivingComplete" ---
    for thisComponent in drivingComplete.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for drivingComplete
    drivingComplete.tStop = globalClock.getTime(format='float')
    drivingComplete.tStopRefresh = tThisFlipGlobal
    thisExp.addData('drivingComplete.stopped', drivingComplete.tStop)
    # store data for thisExp (ExperimentHandler)
    thisExp.addData('drivingcompleteclick.x', drivingcompleteclick.x)
    thisExp.addData('drivingcompleteclick.y', drivingcompleteclick.y)
    thisExp.addData('drivingcompleteclick.leftButton', drivingcompleteclick.leftButton)
    thisExp.addData('drivingcompleteclick.midButton', drivingcompleteclick.midButton)
    thisExp.addData('drivingcompleteclick.rightButton', drivingcompleteclick.rightButton)
    thisExp.addData('drivingcompleteclick.time', drivingcompleteclick.time)
    thisExp.nextEntry()
    # the Routine "drivingComplete" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "complete" ---
    # create an object to store info about Routine complete
    complete = data.Routine(
        name='complete',
        components=[thankyouimage],
    )
    complete.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from lastMouseClick
    mouseClicks.status = STARTED
    # store start times for complete
    complete.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    complete.tStart = globalClock.getTime(format='float')
    complete.status = STARTED
    thisExp.addData('complete.started', complete.tStart)
    complete.maxDuration = None
    # keep track of which components have finished
    completeComponents = complete.components
    for thisComponent in complete.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "complete" ---
    complete.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *thankyouimage* updates
        
        # if thankyouimage is starting this frame...
        if thankyouimage.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            thankyouimage.frameNStart = frameN  # exact frame index
            thankyouimage.tStart = t  # local t and not account for scr refresh
            thankyouimage.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(thankyouimage, 'tStartRefresh')  # time at next scr refresh
            # update status
            thankyouimage.status = STARTED
            thankyouimage.setAutoDraw(True)
        
        # if thankyouimage is active this frame...
        if thankyouimage.status == STARTED:
            # update params
            pass
        # Run 'Each Frame' code from lastMouseClick
        # end when mouse clicked
        
        if mouseClicks.status == STARTED and t > 1.0:  # only update if started and not finished!
            buttons = mouseClicks.getPressed()
            if sum(buttons) > 0:  # state changed to a new click
                # check if the mouse was inside our 'clickable' objects
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=complete,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            complete.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in complete.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "complete" ---
    for thisComponent in complete.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for complete
    complete.tStop = globalClock.getTime(format='float')
    complete.tStopRefresh = tThisFlipGlobal
    thisExp.addData('complete.stopped', complete.tStop)
    thisExp.nextEntry()
    # the Routine "complete" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # run any 'at exit' functions
    for fcn in runAtExit:
        fcn()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)
