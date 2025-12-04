/********************* 
 * Drivingstudy *
 *********************/

import { core, data, sound, util, visual, hardware } from './lib/psychojs-2025.1.1.js';
const { PsychoJS } = core;
const { TrialHandler, MultiStairHandler } = data;
const { Scheduler } = util;
//some handy aliases as in the psychopy scripts;
const { abs, sin, cos, PI: pi, sqrt } = Math;
const { round } = util;


// store info about the experiment session:
let expName = 'drivingStudy';  // from the Builder filename that created this script
let expInfo = {
    '': '',
};
let PILOTING = util.getUrlParameters().has('__pilotToken');

// Start code blocks for 'Before Experiment'
chosenCharacter = 'bugs/checker_block40.png'
obSizes = 0.3

function uniform(min, max) { // min and max included 
    return (Math.random() * (max - min)) + min
}


function any(iterable) {
    for (var index = 0; index < iterable.length; index++) {
        if (iterable[index]) return true;
    }
    return false;
}


function toDegrees (angle) {
  return angle * (180 / Math.PI);
}


function toRadians (angle) {
  return angle * (Math.PI / 180);
}


function shuffle(array) {
  var currentIndex = array.length, temporaryValue, randomIndex;

  // While there remain elements to shuffle...
  while (0 !== currentIndex) {

    // Pick a remaining element...
    randomIndex = Math.floor(Math.random() * currentIndex);
    currentIndex -= 1;

    // And swap it with the current element.
    temporaryValue = array[currentIndex];
    array[currentIndex] = array[randomIndex];
    array[randomIndex] = temporaryValue;
  }

  return array;
}

var pattName
var pattNameRed
var pattNameGreen
var obSizes
var numlevels
var nextLevel
var frameTolerance
var x
var y
var tThisFlipGlobal 
var chosenCharacter
var frameDur
var instructionsClock
var instructionsImage
var intromouseclick
var chooseCharacterClock
var chooseCharText
var trialIntroClock
var helpTextStim
var clickToBegin
var trialClock
var infoText
var completeClock
var globalClock
var routineTimer
var t
var frameN
var continueRoutine
var gotValidClick
var instructionsComponents
var prevButtonState
var choseCharText
var helpTextStim
var _mouseButtons
var _mouseXYs
var chooseCharacterMouseClick
var charNames
var ra
var rb
var rc
var ca
var cb
var cc
var helpTextStrin
var charLocs
var charObjs
var manualComponents
var chooseCharacterComponents
var buttons
var endRoutineAt
var trials
var currentLoop
var infoTxt
var helpText
var trialIntroComponents
var numTarg
var numDist
var useLeaves
var totalObjects
var keepGoing
var allLocs
var minDist
var allDists
var tooClose
var newX
var newY
var dx
var dy
var noOverlap
var mouseNotified
var mouseClicks
var staticTime
var movingTime
var pauseAfterChangeAndClick
var endRoutineAt
var responseStartTime
var boxX
var boxY
var numClicked
var numCorrectClicked
var targDir
var targVec
var targPos
var targObjs
var targName
var distName
var locIndx
var distDir
var distVec
var distObjs
var locIndx
var distPos
var trialComponents
var responsesDue
var completeComponents
var stimImages = []
var allStimNames
var resourceList
var patterns
var blockSizes
var numTargets
var numDistractors
var leavesOn
var speeds
var backgrounds
var experimentDataSv
var pattNameIndx
var speedIndx
var distNameIndx
var targNameIndx
var levelsIndx
var scoresIndx
var completeIndx
var mainStartPadLevels
var mainStartPadScores
var mainStartPadComplete
var practiceDataSv
var prepracClock
var practrialintroClock
var helpTextStrin_2
var clickToBegin_2
var practrialClock
var backgroundImage_2
var infoText_2
var premainClock
var mainStudytext
var backgroundImage
var sliderResponseClock
var gamerTitle
var gamerSlider
var sportTitle
var sportSlider
var clickToContinueTxt
var clickToContinueTxtMse
var thankyouimage
var experimentData
var infoEndTxt
var isPractice
var prepracComponents
var pracLoop
var currBugName
var currBugNameTarg
var currBugNameDist
var currBugSpeed
var practrialintroComponents
var practrialComponents

var stroopStimuli
var steerX
var steerY
var steerSz
var signX
var signY
var steerSection
var carX
var carY
var carWid
var carLen
var odometerStr
var odometerColour
var midX
var currPos
var clickableList
var bestIndx
var currDist
var newDist
var prevX
var prevY

// Run 'Before Experiment' code from JSresourceListInPython
resourceList = [{"name": "conditionsPrac.csv", "path": "resources/conditionsPrac.csv"}, {"name": "conditions.csv", "path": "resources/conditions.csv"}, {"name": "rock.png", "path": "resources/rock.png"}, {"name": "car.png", "path": "resources/car.png"}, {"name": "phone.png", "path": "resources/phone.png"}, {"name": "drivingControl.png", "path": "resources/drivingControl.png"}, {"name": "mixkit-positive-notification-951.wav", "path": "resources/mixkit-positive-notification-951.wav"}, {"name": "Slide1.JPG", "path": "resources/Slide1.JPG"}, {"name": "Slide2.JPG", "path": "resources/Slide2.JPG"}, {"name": "Slide3.JPG", "path": "resources/Slide3.JPG"}, {"name": "Slide4.JPG", "path": "resources/Slide4.JPG"}, {"name": "Slide5.JPG", "path": "resources/Slide5.JPG"}, {"name": "Slide6.JPG", "path": "resources/Slide6.JPG"}];

// Run 'Before Experiment' code from code
frameTolerance = 0.001;
steerX = 0.35;
steerY = (- 0.35);
steerSz = 0.22;
signX = (- 0.4);
signY = 0.42;
joyX = 0.3;
joyY = (- 0.42);
joyOpacity = 0;
steerSection = (steerSz / 3);
carX = 0;
carY = (- 0.4);
carWid = 0.05;
carLen = 0.1;
odometerStr = "";
odometerColour = "green";

// init psychoJS:
const psychoJS = new PsychoJS({
  debug: true
});

// open window:
psychoJS.openWindow({
  fullscr: false,
  color: new util.Color([0, 0, 0]),
  units: 'height',
  waitBlanking: true,
  backgroundImage: '',
  backgroundFit: 'none',
});
// schedule the experiment:
psychoJS.schedule(psychoJS.gui.DlgFromDict({
  dictionary: expInfo,
  title: expName
}));

const flowScheduler = new Scheduler(psychoJS);
const dialogCancelScheduler = new Scheduler(psychoJS);
psychoJS.scheduleCondition(function() { return (psychoJS.gui.dialogComponent.button === 'OK'); },flowScheduler, dialogCancelScheduler);

// flowScheduler gets run if the participants presses OK
flowScheduler.add(updateInfo); // add timeStamp
flowScheduler.add(experimentInit);
flowScheduler.add(partInfoRoutineBegin());
flowScheduler.add(partInfoRoutineEachFrame());
flowScheduler.add(partInfoRoutineEnd());
flowScheduler.add(instructionsRoutineBegin());
flowScheduler.add(instructionsRoutineEachFrame());
flowScheduler.add(instructionsRoutineEnd());
flowScheduler.add(prepracRoutineBegin());
flowScheduler.add(prepracRoutineEachFrame());
flowScheduler.add(prepracRoutineEnd());
const pracLoopLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(pracLoopLoopBegin(pracLoopLoopScheduler));
flowScheduler.add(pracLoopLoopScheduler);
flowScheduler.add(pracLoopLoopEnd);


flowScheduler.add(premainRoutineBegin());
flowScheduler.add(premainRoutineEachFrame());
flowScheduler.add(premainRoutineEnd());
const condLoopMainLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(condLoopMainLoopBegin(condLoopMainLoopScheduler));
flowScheduler.add(condLoopMainLoopScheduler);
flowScheduler.add(condLoopMainLoopEnd);


flowScheduler.add(drivingCompleteRoutineBegin());
flowScheduler.add(drivingCompleteRoutineEachFrame());
flowScheduler.add(drivingCompleteRoutineEnd());
flowScheduler.add(completeRoutineBegin());
flowScheduler.add(completeRoutineEachFrame());
flowScheduler.add(completeRoutineEnd());
flowScheduler.add(quitPsychoJS, 'Thank you for your patience.', true);

// quit if user presses Cancel in dialog box:
dialogCancelScheduler.add(quitPsychoJS, 'Thank you for your patience.', false);

psychoJS.start({
  expName: expName,
  expInfo: expInfo,
  });
  
psychoJS.experimentLogger.setLevel(core.Logger.ServerLevel.EXP);


var currentLoop;
var frameDur;
async function updateInfo() {
  currentLoop = psychoJS.experiment;  // right now there are no loops
  expInfo['date'] = util.MonotonicClock.getDateStr();  // add a simple timestamp
  expInfo['expName'] = expName;
  expInfo['psychopyVersion'] = '2025.1.1';
  expInfo['OS'] = window.navigator.platform;


  // store frame rate of monitor if we can measure it successfully
  expInfo['frameRate'] = psychoJS.window.getActualFrameRate();
  if (typeof expInfo['frameRate'] !== 'undefined')
    frameDur = 1.0 / Math.round(expInfo['frameRate']);
  else
    frameDur = 1.0 / 60.0; // couldn't get a reliable measure so guess

  // add info from the URL:
  util.addInfoFromUrl(expInfo);
  

  
  psychoJS.experiment.dataFileName = (("." + "/") + `data/${expName}_${expInfo["date"]}`);
  psychoJS.experiment.field_separator = '\t';


  return Scheduler.Event.NEXT;
}


var partInfoClock;
var image_instr1;
var mouse;
var instructionsClock;
var stroopStimuli;
var obSizes;
var instructionsImage;
var mouseClicks;
var prepracClock;
var prePracImage;
var mouseToBeginPrac;
var trialClock;
var joyX;
var joyY;
var joyOpacity;
var steeringimage;
var carimage;
var joyLocation;
var odometerText;
var redcircle;
var whitecircle;
var speedlimittext;
var phoneImage;
var greenRect;
var yellowRect;
var blueRect;
var stroopStringStim;
var blockMusicSnd;
var notificationSnd;
var trialKeyPress;
var premainClock;
var preMainImage;
var preMainMouse;
var drivingCompleteClock;
var drivingcompleteimage;
var drivingcompleteclick;
var completeClock;
var thankyouimage;
var globalClock;
var routineTimer;
async function experimentInit() {
  // Initialize components for Routine "partInfo"
  partInfoClock = new util.Clock();
  image_instr1 = new visual.ImageStim({
    win : psychoJS.window,
    name : 'image_instr1', units : undefined, 
    image : 'Slide1.JPG', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : [1, 1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : 0.0 
  });
  mouse = new core.Mouse({
    win: psychoJS.window,
  });
  mouse.mouseClock = new util.Clock();
  // Initialize components for Routine "instructions"
  instructionsClock = new util.Clock();
  // Run 'Begin Experiment' code from stimuliSetup
  stroopStimuli = [["yellow", "yellow", "cong"], ["green", "green", "cong"], ["blue", "blue", "cong"], ["blue", "green", "incong"], ["yellow", "blue", "incong"], ["green", "yellow", "incong"]];
  obSizes = [0.05, 0.05];
  
  instructionsImage = new visual.ImageStim({
    win : psychoJS.window,
    name : 'instructionsImage', units : undefined, 
    image : 'Slide2.JPG', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : [1.0, 1.0],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -1.0 
  });
  // Run 'Begin Experiment' code from mousecode
  mouseClicks = new core.Mouse({
      win: psychoJS.window,
    });
  mouseClicks.mouseClock = new util.Clock();
  mouseClicks.clicked_name = [];
  mouseClicks.tStart = null;
  mouseClicks.tStop = null;
  mouseClicks.tStartRefresh = null;
  mouseClicks.tStopRefresh = null;
  if (("status" in mouseClicks)) {
      mouseClicks.status = NOT_STARTED;
  }
  
  // Initialize components for Routine "preprac"
  prepracClock = new util.Clock();
  prePracImage = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prePracImage', units : undefined, 
    image : 'Slide3.JPG', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : [1.0, 1.0],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -1.0 
  });
  mouseToBeginPrac = new core.Mouse({
    win: psychoJS.window,
  });
  mouseToBeginPrac.mouseClock = new util.Clock();
  // Initialize components for Routine "trial"
  trialClock = new util.Clock();
  // Run 'Begin Experiment' code from code
  joyX = (- 0.3);
  joyY = (- 0.42);
  joyOpacity = 0;
  
  steeringimage = new visual.ImageStim({
    win : psychoJS.window,
    name : 'steeringimage', units : undefined, 
    image : 'drivingControl.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [steerX, steerY], 
    draggable: false,
    size : [steerSz, steerSz],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -1.0 
  });
  carimage = new visual.ImageStim({
    win : psychoJS.window,
    name : 'carimage', units : undefined, 
    image : 'car.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : 1.0,
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -2.0 
  });
  joyLocation = new visual.Polygon({
    win: psychoJS.window, name: 'joyLocation', 
    edges: 100, size:[0.01, 0.01],
    ori: 0.0, 
    pos: [0, 0], 
    draggable: false, 
    anchor: 'center', 
    lineWidth: 1.0, 
    lineColor: new util.Color('red'), 
    fillColor: new util.Color('red'), 
    colorSpace: 'rgb', 
    opacity: 1.0, 
    depth: -3, 
    interpolate: true, 
  });
  
  odometerText = new visual.TextStim({
    win: psychoJS.window,
    name: 'odometerText',
    text: '',
    font: 'Open Sans',
    units: undefined, 
    pos: [(- 0.4), (+ 0.35)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  redcircle = new visual.Polygon({
    win: psychoJS.window, name: 'redcircle', 
    edges: 100, size:[0.09, 0.09],
    ori: 0.0, 
    pos: [signX, signY], 
    draggable: false, 
    anchor: 'center', 
    lineWidth: 1.0, 
    lineColor: new util.Color('red'), 
    fillColor: new util.Color('red'), 
    colorSpace: 'rgb', 
    opacity: undefined, 
    depth: -5, 
    interpolate: true, 
  });
  
  whitecircle = new visual.Polygon({
    win: psychoJS.window, name: 'whitecircle', 
    edges: 100, size:[0.07, 0.07],
    ori: 0.0, 
    pos: [signX, signY], 
    draggable: false, 
    anchor: 'center', 
    lineWidth: 1.0, 
    lineColor: new util.Color('white'), 
    fillColor: new util.Color('white'), 
    colorSpace: 'rgb', 
    opacity: undefined, 
    depth: -6, 
    interpolate: true, 
  });
  
  speedlimittext = new visual.TextStim({
    win: psychoJS.window,
    name: 'speedlimittext',
    text: '',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('black'),  opacity: undefined,
    depth: -7.0 
  });
  
  phoneImage = new visual.ImageStim({
    win : psychoJS.window,
    name : 'phoneImage', units : undefined, 
    image : 'phone.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : 1.0,
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  greenRect = new visual.Rect ({
    win: psychoJS.window, name: 'greenRect', 
    width: [1.0, 1.0][0], height: [1.0, 1.0][1],
    ori: 0.0, 
    pos: [0, 0], 
    draggable: false, 
    anchor: 'center', 
    lineWidth: 1.0, 
    lineColor: new util.Color('green'), 
    fillColor: new util.Color('green'), 
    colorSpace: 'rgb', 
    opacity: undefined, 
    depth: -9, 
    interpolate: true, 
  });
  
  yellowRect = new visual.Rect ({
    win: psychoJS.window, name: 'yellowRect', 
    width: [1.0, 1.0][0], height: [1.0, 1.0][1],
    ori: 0.0, 
    pos: [0, 0], 
    draggable: false, 
    anchor: 'center', 
    lineWidth: 1.0, 
    lineColor: new util.Color('yellow'), 
    fillColor: new util.Color('yellow'), 
    colorSpace: 'rgb', 
    opacity: undefined, 
    depth: -10, 
    interpolate: true, 
  });
  
  blueRect = new visual.Rect ({
    win: psychoJS.window, name: 'blueRect', 
    width: [1.0, 1.0][0], height: [1.0, 1.0][1],
    ori: 0.0, 
    pos: [0, 0], 
    draggable: false, 
    anchor: 'center', 
    lineWidth: 1.0, 
    lineColor: new util.Color('blue'), 
    fillColor: new util.Color('blue'), 
    colorSpace: 'rgb', 
    opacity: undefined, 
    depth: -11, 
    interpolate: true, 
  });
  
  stroopStringStim = new visual.TextStim({
    win: psychoJS.window,
    name: 'stroopStringStim',
    text: '',
    font: 'Open Sans',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 1.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -12.0 
  });
  
  blockMusicSnd = new sound.Sound({
      win: psychoJS.window,
      value: 'A',
      secs: 2,
      });
  blockMusicSnd.setVolume(1.0);
  blockMusicSnd.isPlaying = false;
  blockMusicSnd.isFinished = false;
  notificationSnd = new sound.Sound({
      win: psychoJS.window,
      value: 'A',
      secs: 2,
      });
  notificationSnd.setVolume(1.0);
  notificationSnd.isPlaying = false;
  notificationSnd.isFinished = false;
  trialKeyPress = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "premain"
  premainClock = new util.Clock();
  preMainImage = new visual.ImageStim({
    win : psychoJS.window,
    name : 'preMainImage', units : undefined, 
    image : 'Slide4.JPG', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : [1.0, 1.0],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -1.0 
  });
  preMainMouse = new core.Mouse({
    win: psychoJS.window,
  });
  preMainMouse.mouseClock = new util.Clock();
  // Initialize components for Routine "drivingComplete"
  drivingCompleteClock = new util.Clock();
  drivingcompleteimage = new visual.ImageStim({
    win : psychoJS.window,
    name : 'drivingcompleteimage', units : undefined, 
    image : 'Slide5.JPG', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : [1.0, 1.0],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : 0.0 
  });
  drivingcompleteclick = new core.Mouse({
    win: psychoJS.window,
  });
  drivingcompleteclick.mouseClock = new util.Clock();
  // Initialize components for Routine "complete"
  completeClock = new util.Clock();
  thankyouimage = new visual.ImageStim({
    win : psychoJS.window,
    name : 'thankyouimage', units : undefined, 
    image : 'Slide6.JPG', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0], 
    draggable: false,
    size : [0.95, 0.95],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : 0.0 
  });
  // Create some handy timers
  globalClock = new util.Clock();  // to track the time since experiment started
  routineTimer = new util.CountdownTimer();  // to track time remaining of each (non-slip) routine
  
  return Scheduler.Event.NEXT;
}


var t;
var frameN;
var continueRoutine;
var routineForceEnded;
var partInfoMaxDurationReached;
var gotValidClick;
var partInfoMaxDuration;
var partInfoComponents;
function partInfoRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'partInfo' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    partInfoClock.reset();
    routineTimer.reset();
    partInfoMaxDurationReached = false;
    // update component parameters for each repeat
    // setup some python lists for storing info about the mouse
    gotValidClick = false; // until a click is received
    partInfoMaxDuration = null
    // keep track of which components have finished
    partInfoComponents = [];
    partInfoComponents.push(image_instr1);
    partInfoComponents.push(mouse);
    
    for (const thisComponent of partInfoComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


var prevButtonState;
var _mouseButtons;
function partInfoRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'partInfo' ---
    // get current time
    t = partInfoClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *image_instr1* updates
    if (t >= 0.0 && image_instr1.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      image_instr1.tStart = t;  // (not accounting for frame time here)
      image_instr1.frameNStart = frameN;  // exact frame index
      
      image_instr1.setAutoDraw(true);
    }
    
    
    // if image_instr1 is active this frame...
    if (image_instr1.status === PsychoJS.Status.STARTED) {
    }
    
    // *mouse* updates
    if (t >= 0.0 && mouse.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      mouse.tStart = t;  // (not accounting for frame time here)
      mouse.frameNStart = frameN;  // exact frame index
      
      mouse.status = PsychoJS.Status.STARTED;
      mouse.mouseClock.reset();
      prevButtonState = mouse.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if mouse is active this frame...
    if (mouse.status === PsychoJS.Status.STARTED) {
      _mouseButtons = mouse.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // end routine on response
          continueRoutine = false;
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of partInfoComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function partInfoRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'partInfo' ---
    for (const thisComponent of partInfoComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    // store data for psychoJS.experiment (ExperimentHandler)
    // the Routine "partInfo" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var instructionsMaxDurationReached;
var instructionsMaxDuration;
var instructionsComponents;
function instructionsRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'instructions' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    instructionsClock.reset();
    routineTimer.reset();
    instructionsMaxDurationReached = false;
    // update component parameters for each repeat
    instructionsMaxDuration = null
    // keep track of which components have finished
    instructionsComponents = [];
    instructionsComponents.push(instructionsImage);
    
    for (const thisComponent of instructionsComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


var buttons;
function instructionsRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'instructions' ---
    // get current time
    t = instructionsClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *instructionsImage* updates
    if (t >= 0.0 && instructionsImage.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      instructionsImage.tStart = t;  // (not accounting for frame time here)
      instructionsImage.frameNStart = frameN;  // exact frame index
      
      instructionsImage.setAutoDraw(true);
    }
    
    
    // if instructionsImage is active this frame...
    if (instructionsImage.status === PsychoJS.Status.STARTED) {
    }
    
    // Run 'Each Frame' code from mousecode
    buttons = mouseClicks.getPressed();
    if ((util.sum(buttons) > 0)) {
        continueRoutine = false;
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of instructionsComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function instructionsRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'instructions' ---
    for (const thisComponent of instructionsComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    // the Routine "instructions" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prepracMaxDurationReached;
var infoEndTxt;
var isPractice;
var firstLoop;
var prepracMaxDuration;
var prepracComponents;
function prepracRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'preprac' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prepracClock.reset();
    routineTimer.reset();
    prepracMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from code_4
    infoEndTxt = "Click Screen To Start A Practice Trial";
    isPractice = true;
    firstLoop = true;
    
    // setup some python lists for storing info about the mouseToBeginPrac
    gotValidClick = false; // until a click is received
    prepracMaxDuration = null
    // keep track of which components have finished
    prepracComponents = [];
    prepracComponents.push(prePracImage);
    prepracComponents.push(mouseToBeginPrac);
    
    for (const thisComponent of prepracComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


function prepracRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'preprac' ---
    // get current time
    t = prepracClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *prePracImage* updates
    if (t >= 0.0 && prePracImage.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prePracImage.tStart = t;  // (not accounting for frame time here)
      prePracImage.frameNStart = frameN;  // exact frame index
      
      prePracImage.setAutoDraw(true);
    }
    
    
    // if prePracImage is active this frame...
    if (prePracImage.status === PsychoJS.Status.STARTED) {
    }
    
    // *mouseToBeginPrac* updates
    if (t >= 2 && mouseToBeginPrac.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      mouseToBeginPrac.tStart = t;  // (not accounting for frame time here)
      mouseToBeginPrac.frameNStart = frameN;  // exact frame index
      
      mouseToBeginPrac.status = PsychoJS.Status.STARTED;
      mouseToBeginPrac.mouseClock.reset();
      prevButtonState = mouseToBeginPrac.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if mouseToBeginPrac is active this frame...
    if (mouseToBeginPrac.status === PsychoJS.Status.STARTED) {
      _mouseButtons = mouseToBeginPrac.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // end routine on response
          continueRoutine = false;
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of prepracComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prepracRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'preprac' ---
    for (const thisComponent of prepracComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    // store data for psychoJS.experiment (ExperimentHandler)
    // the Routine "preprac" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var pracLoop;
function pracLoopLoopBegin(pracLoopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    pracLoop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 1, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'conditionsPrac.csv',
      seed: undefined, name: 'pracLoop'
    });
    psychoJS.experiment.addLoop(pracLoop); // add the loop to the experiment
    currentLoop = pracLoop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    for (const thisPracLoop of pracLoop) {
      snapshot = pracLoop.getSnapshot();
      pracLoopLoopScheduler.add(importConditions(snapshot));
      pracLoopLoopScheduler.add(trialRoutineBegin(snapshot));
      pracLoopLoopScheduler.add(trialRoutineEachFrame());
      pracLoopLoopScheduler.add(trialRoutineEnd(snapshot));
      pracLoopLoopScheduler.add(pracLoopLoopEndIteration(pracLoopLoopScheduler, snapshot));
    }
    
    return Scheduler.Event.NEXT;
  }
}


async function pracLoopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(pracLoop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function pracLoopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var condLoopMain;
function condLoopMainLoopBegin(condLoopMainLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    condLoopMain = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 1, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'conditions.csv',
      seed: undefined, name: 'condLoopMain'
    });
    psychoJS.experiment.addLoop(condLoopMain); // add the loop to the experiment
    currentLoop = condLoopMain;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    for (const thisCondLoopMain of condLoopMain) {
      snapshot = condLoopMain.getSnapshot();
      condLoopMainLoopScheduler.add(importConditions(snapshot));
      condLoopMainLoopScheduler.add(trialRoutineBegin(snapshot));
      condLoopMainLoopScheduler.add(trialRoutineEachFrame());
      condLoopMainLoopScheduler.add(trialRoutineEnd(snapshot));
      condLoopMainLoopScheduler.add(condLoopMainLoopEndIteration(condLoopMainLoopScheduler, snapshot));
    }
    
    return Scheduler.Event.NEXT;
  }
}


async function condLoopMainLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(condLoopMain);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function condLoopMainLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var trialMaxDurationReached;
var prevClosestMidY;
var numLeftRocks;
var numRightRocks;
var phoneXsz;
var speedStep;
var steerStep;
var odometerStr;
var scaleScreenHeight;
var carmxmsec;
var carmxaccel;
var maxBoulderSpeed;
var totalObjects;
var keepGoing;
var bolderSpeed;
var midRoadsX;
var midRoadsY;
var yGap;
var leftRocks;
var rightRocks;
var noOverlap;
var mouseNotified;
var staticTime;
var endRoutineAt;
var responseStartTime;
var carX;
var numClicked;
var numCorrectClicked;
var leftObjs;
var rightObjs;
var currSpeedLimit;
var speedLimitChange;
var rockName;
var locIndx;
var trialStartedTime;
var stroopLIVE;
var stroopTxt;
var stroopColour;
var nextStroopTime;
var _trialKeyPress_allKeys;
var trialMaxDuration;
var trialComponents;
function trialRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'trial' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    trialClock.reset();
    routineTimer.reset();
    trialMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from code
    prevClosestMidY = 0;
    numLeftRocks = numbolders;
    numRightRocks = numbolders;
    phoneXsz = (phoneYsz * 0.611);
    speedStep = 0.001;
    steerStep = 0.01;
    odometerStr = (0.0.toString() + "MPH");
    scaleScreenHeight = ((1 / carLen) * 5);
    carmxmsec = ((carmxkmh * 1000) / (60 * 60));
    carmxaccel = (0.0045 / (1 / frameDur));
    maxBoulderSpeed = ((carmxmsec / scaleScreenHeight) / (1 / frameDur));
    totalObjects = (numLeftRocks + numRightRocks);
    keepGoing = true;
    if (firstLoop) {
        firstLoop = false;
        bolderSpeed = 0.001;
        midRoadsX = [];
        midRoadsY = [];
        yGap = ((ylimMx - ylimMn) / numbolders);
        for (var ystep, _pj_c = 0, _pj_a = util.range(numbolders), _pj_b = _pj_a.length; (_pj_c < _pj_b); _pj_c += 1) {
            ystep = _pj_a[_pj_c];
            midRoadsY.push((ylimMx - (ystep * yGap)));
        }
        leftRocks = [];
        rightRocks = [];
        for (var countNum, _pj_c = 0, _pj_a = util.range(numLeftRocks), _pj_b = _pj_a.length; (_pj_c < _pj_b); _pj_c += 1) {
            countNum = _pj_a[_pj_c];
            keepGoing = true;
            while (keepGoing) {
                tooClose = false;
                if ((countNum === 0)) {
                    midX = uniform(xlimMn, xlimMx);
                } else {
                    midX = (uniform((- xerr), xerr) + midRoadsX.slice((- 1))[0]);
                }
                if (((midX + (roadWidth / 2)) > xlimMx)) {
                    tooClose = true;
                }
                if (((midX - (roadWidth / 2)) < xlimMn)) {
                    tooClose = true;
                }
                if ((tooClose === false)) {
                    keepGoing = false;
                }
            }
            midRoadsX.push(midX);
        }
        noOverlap = false;
        mouseNotified = false;
        [x, y] = [null, null];
        gotValidClick = false;
        staticTime = 0;
        endRoutineAt = (trialSec + staticTime);
        responseStartTime = (staticTime * 0.0);
        carX = midRoadsX.slice((- 1))[0];
        numClicked = 0;
        numCorrectClicked = 0;
        leftObjs = [];
        rightObjs = [];
    }
    util.shuffle(speedLimits);
    currSpeedLimit = (speedLimits[0] * 1);
    speedLimitChange = (responseStartTime + speedlimitinterval);
    rockName = "rock.png";
    locIndx = 0;
    for (var bNum, _pj_c = 0, _pj_a = util.range(numbolders), _pj_b = _pj_a.length; (_pj_c < _pj_b); _pj_c += 1) {
        bNum = _pj_a[_pj_c];
        leftObjs.push(new visual.ImageStim({"win": psychoJS.window, "name": rockName, "image": rockName, "mask": null, "ori": 0, "pos": [(midRoadsX[bNum] - (roadWidth / 2)), midRoadsY[bNum]], "size": obSizes, "color": [1, 1, 1], "colorSpace": "rgb", "opacity": 1, "flipHoriz": false, "flipVert": false, "texRes": 128, "interpolate": true, "depth": 0.0}));
        leftObjs.slice((- 1))[0].clicked = false;
        locIndx = (locIndx + 1);
        rightObjs.push(new visual.ImageStim({"win": psychoJS.window, "name": rockName, "image": rockName, "mask": null, "ori": 0, "pos": [(midRoadsX[bNum] + (roadWidth / 2)), midRoadsY[bNum]], "size": obSizes, "color": [1, 1, 1], "colorSpace": "rgb", "opacity": 1, "flipHoriz": false, "flipVert": false, "texRes": 128, "interpolate": true, "depth": 0.0}));
        rightObjs.slice((- 1))[0].clicked = false;
        locIndx = (locIndx + 1);
    }
    for (var thisComponent, _pj_c = 0, _pj_a = leftObjs, _pj_b = _pj_a.length; (_pj_c < _pj_b); _pj_c += 1) {
        thisComponent = _pj_a[_pj_c];
        thisComponent.tStart = null;
        thisComponent.tStop = null;
        thisComponent.tStartRefresh = null;
        thisComponent.tStopRefresh = null;
        thisComponent.status = NOT_STARTED;
    }
    for (var thisComponent, _pj_c = 0, _pj_a = rightObjs, _pj_b = _pj_a.length; (_pj_c < _pj_b); _pj_c += 1) {
        thisComponent = _pj_a[_pj_c];
        thisComponent.tStart = null;
        thisComponent.tStop = null;
        thisComponent.tStartRefresh = null;
        thisComponent.tStopRefresh = null;
        thisComponent.status = NOT_STARTED;
    }
    mouseClicks.status = NOT_STARTED;
    continueRoutine = true;
    trialStartedTime = globalClock.getTime({"format": "float"});
    stroopLIVE = false;
    stroopTxt = "";
    stroopColour = [(195 / 255), (195 / 255), (195 / 255)];
    nextStroopTime = stroopInterval;
    if (blockSound) {
        blockMusicSnd.frameNStart = frameN;
        blockMusicSnd.tStart = t;
        blockMusicSnd.tStartRefresh = tThisFlipGlobal;
        psychoJS.experiment.addData("blockMusicSnd.started", tThisFlipGlobal);
        blockMusicSnd.status = PsychoJS.Status.STARTED;
        blockMusicSnd.setVolume(1.0);
        blockMusicSnd.play({"when": psychoJS.window});
    }
    
    carimage.setSize([carWid, carLen]);
    speedlimittext.setPos([signX, signY]);
    phoneImage.setPos([phoneX, phoneY]);
    phoneImage.setSize([phoneXsz, phoneYsz]);
    greenRect.setPos([(phoneX - (phoneXsz / 3.2)), (phoneY - (phoneYsz / 2.3))]);
    greenRect.setSize([(phoneXsz / 3.4), (phoneYsz / 12)]);
    yellowRect.setPos([(phoneX + (phoneXsz / 3.2)), (phoneY - (phoneYsz / 2.3))]);
    yellowRect.setSize([(phoneXsz / 3.4), (phoneYsz / 12)]);
    blueRect.setPos([phoneX, (phoneY - (phoneYsz / 2.3))]);
    blueRect.setSize([(phoneXsz / 3.4), (phoneYsz / 12)]);
    stroopStringStim.setOri(0.0);
    blockMusicSnd.isFinished = false;
    blockMusicSnd.setValue('mixkit-positive-notification-951.wav');
    blockMusicSnd.secs=2;
    blockMusicSnd.setVolume(0.0);
    notificationSnd.isFinished = false;
    notificationSnd.setValue('mixkit-positive-notification-951.wav');
    notificationSnd.secs=2;
    notificationSnd.setVolume(0.0);
    trialKeyPress.keys = undefined;
    trialKeyPress.rt = undefined;
    _trialKeyPress_allKeys = [];
    trialMaxDuration = null
    // keep track of which components have finished
    trialComponents = [];
    trialComponents.push(steeringimage);
    trialComponents.push(carimage);
    trialComponents.push(joyLocation);
    trialComponents.push(odometerText);
    trialComponents.push(redcircle);
    trialComponents.push(whitecircle);
    trialComponents.push(speedlimittext);
    trialComponents.push(phoneImage);
    trialComponents.push(greenRect);
    trialComponents.push(yellowRect);
    trialComponents.push(blueRect);
    trialComponents.push(stroopStringStim);
    trialComponents.push(blockMusicSnd);
    trialComponents.push(notificationSnd);
    trialComponents.push(trialKeyPress);
    
    for (const thisComponent of trialComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


var _pj;
var tSinceTrial;
var responsesDue;
var mouseXY;
var joyXdiff;
var joyYdiff;
var xResp;
var yResp;
var keys;
var metresPerSec;
var mph;
var odometerColour;
var currCarErr;
var outOfBounds;
var stroopCond;
var stroopStart;
var stroopPressed;
var stroopChosen;
var stroopCorrect;
var stroopTime;
var frameRemains;
function trialRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'trial' ---
    // get current time
    t = trialClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // Run 'Each Frame' code from code
    var _pj;
    function _pj_snippets(container) {
        function in_es6(left, right) {
            if (((right instanceof Array) || ((typeof right) === "string"))) {
                return (right.indexOf(left) > (- 1));
            } else {
                if (((right instanceof Map) || (right instanceof Set) || (right instanceof WeakMap) || (right instanceof WeakSet))) {
                    return right.has(left);
                } else {
                    return (left in right);
                }
            }
        }
        container["in_es6"] = in_es6;
        return container;
    }
    _pj = {};
    _pj_snippets(_pj);
    t = globalClock.getTime({"format": "float"});
    tSinceTrial = (t - trialStartedTime);
    frameN = (frameN + 1);
    for (var bNum, _pj_c = 0, _pj_a = util.range(numbolders), _pj_b = _pj_a.length; (_pj_c < _pj_b); _pj_c += 1) {
        bNum = _pj_a[_pj_c];
        if (((leftObjs[bNum].status === NOT_STARTED) && (tSinceTrial >= (0.0 - frameTolerance)))) {
            leftObjs[bNum].tStart = tSinceTrial;
            leftObjs[bNum].frameNStart = frameN;
            leftObjs[bNum].setAutoDraw(true);
        }
        if (((rightObjs[bNum].status === NOT_STARTED) && (tSinceTrial >= (0.0 - frameTolerance)))) {
            rightObjs[bNum].tStart = tSinceTrial;
            rightObjs[bNum].frameNStart = frameN;
            rightObjs[bNum].setAutoDraw(true);
        }
        if ((tSinceTrial > staticTime)) {
            currPos = [(midRoadsX[bNum] - (roadWidth / 2)), midRoadsY[bNum]];
            currPos[1] = (currPos[1] - bolderSpeed);
            leftObjs[bNum].setPos(currPos, {"log": false});
            currPos = [(midRoadsX[bNum] + (roadWidth / 2)), midRoadsY[bNum]];
            currPos[1] = (currPos[1] - bolderSpeed);
            rightObjs[bNum].setPos(currPos, {"log": false});
            midRoadsY[bNum] = currPos[1];
        }
        if ((midRoadsY[bNum] < ylimMn)) {
            if ((bNum === (numbolders - 1))) {
                midRoadsY[bNum] = (midRoadsY[0] + yGap);
                prevX = midRoadsX[0];
            } else {
                midRoadsY[bNum] = (midRoadsY[(bNum + 1)] + yGap);
                prevX = midRoadsX[(bNum + 1)];
            }
            keepGoing = true;
            while (keepGoing) {
                tooClose = false;
                newX = (uniform((- xerr), xerr) + prevX);
                if (((newX + (roadWidth / 2)) > xlimMx)) {
                    tooClose = true;
                }
                if (((newX - (roadWidth / 2)) < xlimMn)) {
                    tooClose = true;
                }
                if ((tooClose === false)) {
                    keepGoing = false;
                }
            }
            midRoadsX[bNum] = newX;
        }
    }
    if ((tSinceTrial >= speedLimitChange)) {
        util.shuffle(speedLimits);
        currSpeedLimit = (speedLimits[0] * 1);
        speedLimitChange = (tSinceTrial + speedlimitinterval);
    }
    responsesDue = ((mouseClicks.status === NOT_STARTED) && (tSinceTrial >= (responseStartTime - frameTolerance)));
    if (responsesDue) {
        mouseClicks.frameNStart = frameN;
        mouseClicks.tStart = tSinceTrial;
        mouseClicks.status = PsychoJS.Status.STARTED;
        mouseClicks.mouseClock.reset();
        prevButtonState = mouseClicks.getPressed();
        mouseNotified = true;
    }
    if ((mouseClicks.status === PsychoJS.Status.STARTED)) {
        joyOpacity = 0;
        buttons = mouseClicks.getPressed();
        if (((buttons !== prevButtonState) || true)) {
            prevButtonState = buttons;
            if ((util.sum(buttons) > 0)) {
                gotValidClick = false;
                try {
                    clickableList = [steeringimage];
                } catch(e) {
                    clickableList = [steeringimage];
                }
                mouseClicks.clicked_name = [];
                for (var obj, _pj_c = 0, _pj_a = clickableList, _pj_b = _pj_a.length; (_pj_c < _pj_b); _pj_c += 1) {
                    obj = _pj_a[_pj_c];
                    if (obj.contains(mouseClicks)) {
                        gotValidClick = true;
                        mouseClicks.clicked_name.push(obj.name);
                    }
                }
                if ((mouseClicks.clicked_name.length > 0)) {
                    if ((mouseClicks.clicked_name[0] === "steeringimage")) {
                        mouseXY = mouseClicks.getPos();
                        joyX = mouseXY[0];
                        joyY = mouseXY[1];
                        joyXdiff = (joyX - steerX);
                        joyYdiff = (joyY - steerY);
                        xResp = (joyXdiff / (steerSz / 2));
                        yResp = (joyYdiff / (steerSz / 2));
                        joyOpacity = 1;
                        bolderSpeed = (bolderSpeed + (yResp * carmxaccel));
                        carX = (carX + (xResp * steerStep));
                    }
                }
                if ((bolderSpeed < 0)) {
                    bolderSpeed = 0;
                }
                if ((bolderSpeed > maxBoulderSpeed)) {
                    bolderSpeed = maxBoulderSpeed;
                }
            }
        }
    }
    if ((trialKeyPress.status === PsychoJS.Status.STARTED)) {
        keys = trialKeyPress.getKeys({"waitRelease": false});
        if (_pj.in_es6("left", keys)) {
            carX -= 0.002;
        }
        if (_pj.in_es6("right", keys)) {
            carX += 0.002;
        }
        if (_pj.in_es6("up", keys)) {
            bolderSpeed += 0.002;
        }
        if (_pj.in_es6("down", keys)) {
            bolderSpeed -= 0.002;
        }
    }
    metresPerSec = ((bolderSpeed * scaleScreenHeight) * (1 / frameDur));
    mph = (metresPerSec * 2.2369);
    odometerStr = (Number.parseInt(mph).toString() + "MPH");
    odometerColour = "green";
    if ((Number.parseInt(mph) > currSpeedLimit)) {
        odometerColour = "red";
    }
    for (var rangeBolderIndx, _pj_c = 0, _pj_a = util.range(midRoadsY.length), _pj_b = _pj_a.length; (_pj_c < _pj_b); _pj_c += 1) {
        rangeBolderIndx = _pj_a[_pj_c];
        if ((rangeBolderIndx === 0)) {
            bestIndx = rangeBolderIndx;
            currDist = Math.abs((carY - midRoadsY[rangeBolderIndx]));
        } else {
            newDist = Math.abs((carY - midRoadsY[rangeBolderIndx]));
            if ((newDist < currDist)) {
                currDist = newDist;
                bestIndx = rangeBolderIndx;
            }
        }
    }
    if ((prevClosestMidY !== bestIndx)) {
        currCarErr = (midRoadsX[bestIndx] - carX);
        outOfBounds = false;
        if ((currCarErr > (roadWidth / 2))) {
            outOfBounds = true;
        }
        prevClosestMidY = bestIndx;
        psychoJS.experiment.addData("currCarX", carX);
        psychoJS.experiment.addData("leftRock", (midRoadsX[bestIndx] - (roadWidth / 2)));
        psychoJS.experiment.addData("rightRock", (midRoadsX[bestIndx] + (roadWidth / 2)));
        psychoJS.experiment.addData("currCarXErr", currCarErr);
        psychoJS.experiment.addData("outOfBounds", outOfBounds);
        psychoJS.experiment.addData("trialClock", tSinceTrial);
        psychoJS.experiment.addData("currMPH", mph);
        psychoJS.experiment.addData("currSpeedLimit", currSpeedLimit);
        psychoJS.experiment.nextEntry();
    }
    if (((tSinceTrial >= nextStroopTime) && (stroopLIVE === false))) {
        util.shuffle(stroopStimuli);
        stroopTxt = stroopStimuli[0][0];
        stroopColour = stroopStimuli[0][1];
        stroopCond = stroopStimuli[0][2];
        stroopLIVE = true;
        stroopStart = tSinceTrial;
        if (stroopSound) {
            notificationSnd.frameNStart = frameN;
            notificationSnd.tStart = t;
            notificationSnd.tStartRefresh = tThisFlipGlobal;
            psychoJS.experiment.addData("notificationSnd.started", tThisFlipGlobal);
            notificationSnd.status = PsychoJS.Status.STARTED;
            notificationSnd.setVolume(1.0);
            notificationSnd.play({"when": psychoJS.window});
        }
        psychoJS.experiment.addData("stroopStart", stroopStart);
        psychoJS.experiment.addData("stroopCond", stroopCond);
        psychoJS.experiment.addData("stroopTxt", stroopTxt);
        psychoJS.experiment.addData("stroopColour", stroopColour);
    }
    stroopPressed = false;
    stroopChosen = "none";
    if (mouseClicks.isPressedIn(greenRect)) {
        greenRect.fillColor = "white";
        stroopChosen = "green";
        stroopPressed = true;
    } else {
        greenRect.fillColor = "green";
    }
    if (mouseClicks.isPressedIn(yellowRect)) {
        yellowRect.fillColor = "white";
        stroopChosen = "yellow";
        stroopPressed = true;
    } else {
        yellowRect.fillColor = "yellow";
    }
    if (mouseClicks.isPressedIn(blueRect)) {
        blueRect.fillColor = "white";
        stroopChosen = "blue";
        stroopPressed = true;
    } else {
        blueRect.fillColor = "blue";
    }
    if ((stroopLIVE && stroopPressed)) {
        stroopCorrect = (stroopChosen === stroopColour);
        stroopTime = (tSinceTrial - nextStroopTime);
        psychoJS.experiment.addData("stroopCorrect", stroopCorrect);
        psychoJS.experiment.addData("stroopTime", stroopTime);
        psychoJS.experiment.addData("currMPH", mph);
        psychoJS.experiment.addData("currSpeedLimit", currSpeedLimit);
        psychoJS.experiment.nextEntry();
        stroopLIVE = false;
        stroopTxt = "";
        stroopColour = [(195 / 255), (195 / 255), (195 / 255)];
        nextStroopTime = (tSinceTrial + stroopInterval);
    }
    if ((tSinceTrial > endRoutineAt)) {
        continueRoutine = false;
    }
    
    
    // *steeringimage* updates
    if (t >= 0.0 && steeringimage.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      steeringimage.tStart = t;  // (not accounting for frame time here)
      steeringimage.frameNStart = frameN;  // exact frame index
      
      steeringimage.setAutoDraw(true);
    }
    
    
    // if steeringimage is active this frame...
    if (steeringimage.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *carimage* updates
    if (t >= 0.0 && carimage.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      carimage.setPos([carX, carY], false);
      // keep track of start time/frame for later
      carimage.tStart = t;  // (not accounting for frame time here)
      carimage.frameNStart = frameN;  // exact frame index
      
      carimage.setAutoDraw(true);
    }
    
    
    // if carimage is active this frame...
    if (carimage.status === PsychoJS.Status.STARTED) {
      // update params
      carimage.setPos([carX, carY], false);
    }
    
    
    // *joyLocation* updates
    if (t >= 0.0 && joyLocation.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      joyLocation.setOpacity(joyOpacity, false);
      joyLocation.setPos([joyX, joyY], false);
      // keep track of start time/frame for later
      joyLocation.tStart = t;  // (not accounting for frame time here)
      joyLocation.frameNStart = frameN;  // exact frame index
      
      joyLocation.setAutoDraw(true);
    }
    
    
    // if joyLocation is active this frame...
    if (joyLocation.status === PsychoJS.Status.STARTED) {
      // update params
      joyLocation.setOpacity(joyOpacity, false);
      joyLocation.setPos([joyX, joyY], false);
    }
    
    
    // *odometerText* updates
    if (t >= 0.0 && odometerText.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      odometerText.setColor(new util.Color(odometerColour), false);
      odometerText.setText(odometerStr, false);
      // keep track of start time/frame for later
      odometerText.tStart = t;  // (not accounting for frame time here)
      odometerText.frameNStart = frameN;  // exact frame index
      
      odometerText.setAutoDraw(true);
    }
    
    
    // if odometerText is active this frame...
    if (odometerText.status === PsychoJS.Status.STARTED) {
      // update params
      odometerText.setColor(new util.Color(odometerColour), false);
      odometerText.setText(odometerStr, false);
    }
    
    
    // *redcircle* updates
    if (t >= 0.0 && redcircle.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      redcircle.tStart = t;  // (not accounting for frame time here)
      redcircle.frameNStart = frameN;  // exact frame index
      
      redcircle.setAutoDraw(true);
    }
    
    
    // if redcircle is active this frame...
    if (redcircle.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *whitecircle* updates
    if (t >= 0.0 && whitecircle.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      whitecircle.tStart = t;  // (not accounting for frame time here)
      whitecircle.frameNStart = frameN;  // exact frame index
      
      whitecircle.setAutoDraw(true);
    }
    
    
    // if whitecircle is active this frame...
    if (whitecircle.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *speedlimittext* updates
    if (t >= 0.0 && speedlimittext.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      speedlimittext.setText(currSpeedLimit, false);
      // keep track of start time/frame for later
      speedlimittext.tStart = t;  // (not accounting for frame time here)
      speedlimittext.frameNStart = frameN;  // exact frame index
      
      speedlimittext.setAutoDraw(true);
    }
    
    
    // if speedlimittext is active this frame...
    if (speedlimittext.status === PsychoJS.Status.STARTED) {
      // update params
      speedlimittext.setText(currSpeedLimit, false);
    }
    
    
    // *phoneImage* updates
    if (t >= 0.0 && phoneImage.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      phoneImage.tStart = t;  // (not accounting for frame time here)
      phoneImage.frameNStart = frameN;  // exact frame index
      
      phoneImage.setAutoDraw(true);
    }
    
    
    // if phoneImage is active this frame...
    if (phoneImage.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *greenRect* updates
    if (t >= 0.0 && greenRect.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      greenRect.tStart = t;  // (not accounting for frame time here)
      greenRect.frameNStart = frameN;  // exact frame index
      
      greenRect.setAutoDraw(true);
    }
    
    
    // if greenRect is active this frame...
    if (greenRect.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *yellowRect* updates
    if (t >= 0.0 && yellowRect.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      yellowRect.tStart = t;  // (not accounting for frame time here)
      yellowRect.frameNStart = frameN;  // exact frame index
      
      yellowRect.setAutoDraw(true);
    }
    
    
    // if yellowRect is active this frame...
    if (yellowRect.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *blueRect* updates
    if (t >= 0.0 && blueRect.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      blueRect.tStart = t;  // (not accounting for frame time here)
      blueRect.frameNStart = frameN;  // exact frame index
      
      blueRect.setAutoDraw(true);
    }
    
    
    // if blueRect is active this frame...
    if (blueRect.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *stroopStringStim* updates
    if (t >= 0.0 && stroopStringStim.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      stroopStringStim.setColor(new util.Color(stroopColour), false);
      stroopStringStim.setPos([phoneX, phoneY], false);
      stroopStringStim.setText(stroopTxt, false);
      // keep track of start time/frame for later
      stroopStringStim.tStart = t;  // (not accounting for frame time here)
      stroopStringStim.frameNStart = frameN;  // exact frame index
      
      stroopStringStim.setAutoDraw(true);
    }
    
    
    // if stroopStringStim is active this frame...
    if (stroopStringStim.status === PsychoJS.Status.STARTED) {
      // update params
      stroopStringStim.setColor(new util.Color(stroopColour), false);
      stroopStringStim.setPos([phoneX, phoneY], false);
      stroopStringStim.setText(stroopTxt, false);
    }
    
    if (blockMusicSnd.status === STARTED) {
        blockMusicSnd.isPlaying = true;
        if (t >= (blockMusicSnd.getDuration() + blockMusicSnd.tStart)) {
            blockMusicSnd.isFinished = true;
        }
    }
    // start/stop blockMusicSnd
    if (t >= 0.0 && blockMusicSnd.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      blockMusicSnd.tStart = t;  // (not accounting for frame time here)
      blockMusicSnd.frameNStart = frameN;  // exact frame index
      
      psychoJS.window.callOnFlip(function(){ blockMusicSnd.play(); });  // screen flip
      blockMusicSnd.status = PsychoJS.Status.STARTED;
    }
    frameRemains = 0.0 + 2 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (blockMusicSnd.status === PsychoJS.Status.STARTED && t >= frameRemains || blockMusicSnd.isFinished) {
      // keep track of stop time/frame for later
      blockMusicSnd.tStop = t;  // not accounting for scr refresh
      blockMusicSnd.frameNStop = frameN;  // exact frame index
      // update status
      blockMusicSnd.status = PsychoJS.Status.FINISHED;
      // stop playback
      blockMusicSnd.stop();
    }
    if (notificationSnd.status === STARTED) {
        notificationSnd.isPlaying = true;
        if (t >= (notificationSnd.getDuration() + notificationSnd.tStart)) {
            notificationSnd.isFinished = true;
        }
    }
    // start/stop notificationSnd
    if (t >= 0.0 && notificationSnd.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      notificationSnd.tStart = t;  // (not accounting for frame time here)
      notificationSnd.frameNStart = frameN;  // exact frame index
      
      psychoJS.window.callOnFlip(function(){ notificationSnd.play(); });  // screen flip
      notificationSnd.status = PsychoJS.Status.STARTED;
    }
    frameRemains = 0.0 + 2 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (notificationSnd.status === PsychoJS.Status.STARTED && t >= frameRemains || notificationSnd.isFinished) {
      // keep track of stop time/frame for later
      notificationSnd.tStop = t;  // not accounting for scr refresh
      notificationSnd.frameNStop = frameN;  // exact frame index
      // update status
      notificationSnd.status = PsychoJS.Status.FINISHED;
      // stop playback
      notificationSnd.stop();
    }
    
    // *trialKeyPress* updates
    if (t >= 0.0 && trialKeyPress.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      trialKeyPress.tStart = t;  // (not accounting for frame time here)
      trialKeyPress.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { trialKeyPress.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { trialKeyPress.start(); }); // start on screen flip
    }
    
    // if trialKeyPress is active this frame...
    if (trialKeyPress.status === PsychoJS.Status.STARTED) {
      let theseKeys = trialKeyPress.getKeys({keyList: ['up','down','left','right','g','y','b'], waitRelease: false});
      _trialKeyPress_allKeys = _trialKeyPress_allKeys.concat(theseKeys);
      if (_trialKeyPress_allKeys.length > 0) {
        trialKeyPress.keys = _trialKeyPress_allKeys[_trialKeyPress_allKeys.length - 1].name;  // just the last key pressed
        trialKeyPress.rt = _trialKeyPress_allKeys[_trialKeyPress_allKeys.length - 1].rt;
        trialKeyPress.duration = _trialKeyPress_allKeys[_trialKeyPress_allKeys.length - 1].duration;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of trialComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function trialRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'trial' ---
    for (const thisComponent of trialComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    // Run 'End Routine' code from code
    stroopLIVE = false;
    for (var thisComponent, _pj_c = 0, _pj_a = rightObjs, _pj_b = _pj_a.length; (_pj_c < _pj_b); _pj_c += 1) {
        thisComponent = _pj_a[_pj_c];
        if (("setAutoDraw" in thisComponent)) {
            thisComponent.setAutoDraw(false);
        }
    }
    for (var thisComponent, _pj_c = 0, _pj_a = leftObjs, _pj_b = _pj_a.length; (_pj_c < _pj_b); _pj_c += 1) {
        thisComponent = _pj_a[_pj_c];
        if (("setAutoDraw" in thisComponent)) {
            thisComponent.setAutoDraw(false);
        }
    }
    
    blockMusicSnd.stop();  // ensure sound has stopped at end of Routine
    notificationSnd.stop();  // ensure sound has stopped at end of Routine
    trialKeyPress.stop();
    // the Routine "trial" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var premainMaxDurationReached;
var premainMaxDuration;
var premainComponents;
function premainRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'premain' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    premainClock.reset();
    routineTimer.reset();
    premainMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from code_5
    infoEndTxt = "Click Screen To Start A Trial";
    isPractice = false;
    firstLoop = true;
    
    // setup some python lists for storing info about the preMainMouse
    gotValidClick = false; // until a click is received
    premainMaxDuration = null
    // keep track of which components have finished
    premainComponents = [];
    premainComponents.push(preMainImage);
    premainComponents.push(preMainMouse);
    
    for (const thisComponent of premainComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


function premainRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'premain' ---
    // get current time
    t = premainClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *preMainImage* updates
    if (t >= 0.0 && preMainImage.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      preMainImage.tStart = t;  // (not accounting for frame time here)
      preMainImage.frameNStart = frameN;  // exact frame index
      
      preMainImage.setAutoDraw(true);
    }
    
    
    // if preMainImage is active this frame...
    if (preMainImage.status === PsychoJS.Status.STARTED) {
    }
    
    // *preMainMouse* updates
    if (t >= 2 && preMainMouse.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      preMainMouse.tStart = t;  // (not accounting for frame time here)
      preMainMouse.frameNStart = frameN;  // exact frame index
      
      preMainMouse.status = PsychoJS.Status.STARTED;
      preMainMouse.mouseClock.reset();
      prevButtonState = preMainMouse.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if preMainMouse is active this frame...
    if (preMainMouse.status === PsychoJS.Status.STARTED) {
      _mouseButtons = preMainMouse.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          // end routine on response
          continueRoutine = false;
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of premainComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function premainRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'premain' ---
    for (const thisComponent of premainComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    // store data for psychoJS.experiment (ExperimentHandler)
    // the Routine "premain" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var drivingCompleteMaxDurationReached;
var drivingCompleteMaxDuration;
var drivingCompleteComponents;
function drivingCompleteRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'drivingComplete' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    drivingCompleteClock.reset();
    routineTimer.reset();
    drivingCompleteMaxDurationReached = false;
    // update component parameters for each repeat
    // setup some python lists for storing info about the drivingcompleteclick
    // current position of the mouse:
    drivingcompleteclick.x = [];
    drivingcompleteclick.y = [];
    drivingcompleteclick.leftButton = [];
    drivingcompleteclick.midButton = [];
    drivingcompleteclick.rightButton = [];
    drivingcompleteclick.time = [];
    gotValidClick = false; // until a click is received
    drivingCompleteMaxDuration = null
    // keep track of which components have finished
    drivingCompleteComponents = [];
    drivingCompleteComponents.push(drivingcompleteimage);
    drivingCompleteComponents.push(drivingcompleteclick);
    
    for (const thisComponent of drivingCompleteComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


var _mouseXYs;
function drivingCompleteRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'drivingComplete' ---
    // get current time
    t = drivingCompleteClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *drivingcompleteimage* updates
    if (t >= 0.0 && drivingcompleteimage.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      drivingcompleteimage.tStart = t;  // (not accounting for frame time here)
      drivingcompleteimage.frameNStart = frameN;  // exact frame index
      
      drivingcompleteimage.setAutoDraw(true);
    }
    
    
    // if drivingcompleteimage is active this frame...
    if (drivingcompleteimage.status === PsychoJS.Status.STARTED) {
    }
    
    // *drivingcompleteclick* updates
    if (t >= 0.0 && drivingcompleteclick.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      drivingcompleteclick.tStart = t;  // (not accounting for frame time here)
      drivingcompleteclick.frameNStart = frameN;  // exact frame index
      
      drivingcompleteclick.status = PsychoJS.Status.STARTED;
      drivingcompleteclick.mouseClock.reset();
      prevButtonState = drivingcompleteclick.getPressed();  // if button is down already this ISN'T a new click
    }
    
    // if drivingcompleteclick is active this frame...
    if (drivingcompleteclick.status === PsychoJS.Status.STARTED) {
      _mouseButtons = drivingcompleteclick.getPressed();
      if (!_mouseButtons.every( (e,i,) => (e == prevButtonState[i]) )) { // button state changed?
        prevButtonState = _mouseButtons;
        if (_mouseButtons.reduce( (e, acc) => (e+acc) ) > 0) { // state changed to a new click
          _mouseXYs = drivingcompleteclick.getPos();
          drivingcompleteclick.x.push(_mouseXYs[0]);
          drivingcompleteclick.y.push(_mouseXYs[1]);
          drivingcompleteclick.leftButton.push(_mouseButtons[0]);
          drivingcompleteclick.midButton.push(_mouseButtons[1]);
          drivingcompleteclick.rightButton.push(_mouseButtons[2]);
          drivingcompleteclick.time.push(drivingcompleteclick.mouseClock.getTime());
          // end routine on response
          continueRoutine = false;
        }
      }
    }
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of drivingCompleteComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function drivingCompleteRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'drivingComplete' ---
    for (const thisComponent of drivingCompleteComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    // store data for psychoJS.experiment (ExperimentHandler)
    psychoJS.experiment.addData('drivingcompleteclick.x', drivingcompleteclick.x);
    psychoJS.experiment.addData('drivingcompleteclick.y', drivingcompleteclick.y);
    psychoJS.experiment.addData('drivingcompleteclick.leftButton', drivingcompleteclick.leftButton);
    psychoJS.experiment.addData('drivingcompleteclick.midButton', drivingcompleteclick.midButton);
    psychoJS.experiment.addData('drivingcompleteclick.rightButton', drivingcompleteclick.rightButton);
    psychoJS.experiment.addData('drivingcompleteclick.time', drivingcompleteclick.time);
    
    // the Routine "drivingComplete" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var completeMaxDurationReached;
var completeMaxDuration;
var completeComponents;
function completeRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'complete' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    completeClock.reset();
    routineTimer.reset();
    completeMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from lastMouseClick
    mouseClicks.status = PsychoJS.Status.STARTED;
    
    completeMaxDuration = null
    // keep track of which components have finished
    completeComponents = [];
    completeComponents.push(thankyouimage);
    
    for (const thisComponent of completeComponents)
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
    return Scheduler.Event.NEXT;
  }
}


function completeRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'complete' ---
    // get current time
    t = completeClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *thankyouimage* updates
    if (t >= 0.0 && thankyouimage.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      thankyouimage.tStart = t;  // (not accounting for frame time here)
      thankyouimage.frameNStart = frameN;  // exact frame index
      
      thankyouimage.setAutoDraw(true);
    }
    
    
    // if thankyouimage is active this frame...
    if (thankyouimage.status === PsychoJS.Status.STARTED) {
    }
    
    // Run 'Each Frame' code from lastMouseClick
    if (((mouseClicks.status === PsychoJS.Status.STARTED) && (t > 1.0))) {
        buttons = mouseClicks.getPressed();
        if ((util.sum(buttons) > 0)) {
            continueRoutine = false;
        }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    for (const thisComponent of completeComponents)
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
        break;
      }
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function completeRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'complete' ---
    for (const thisComponent of completeComponents) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    }
    // the Routine "complete" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


function importConditions(currentLoop) {
  return async function () {
    psychoJS.importAttributes(currentLoop.getCurrentTrial());
    return Scheduler.Event.NEXT;
    };
}


async function quitPsychoJS(message, isCompleted) {
  // Check for and save orphaned data
  if (psychoJS.experiment.isEntryEmpty()) {
    psychoJS.experiment.nextEntry();
  }
  psychoJS.window.close();
  psychoJS.quit({message: message, isCompleted: isCompleted});
  
  return Scheduler.Event.QUIT;
}
