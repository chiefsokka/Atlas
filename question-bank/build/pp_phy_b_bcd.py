# BCD-INVESTIGATION data for Physics: models + text. All data computed with Python.
import math, random
g = 9.8
I = []
def add(**k): I.append(k)
def sg(x, n): return f"{x:.{n}f}"

def sort_dir(ms): return "rises" if ms[-1] > ms[0] else "falls"

# ---------------------------------------------------------------- data items
add(topic="Forces and motion", diff="MEDIUM", dec=2, noise=0.03, ab=True,
 intro="Nadia studies how the steepness of a ramp affects a low-friction trolley rolling down it. She releases the trolley from rest at the top of a ramp and times how long it takes to travel 1.20 m down the slope. She changes the angle of the ramp using a protractor and repeats each timing three times.",
 ivn="Angle of ramp", ivu="°", xs=[10,15,20,25,30], dvn="Time to travel 1.20 m", dvu="s",
 f=lambda x: math.sqrt(2*1.2/(g*(math.sin(math.radians(x))-0.05*math.cos(math.radians(x))))),
 iv="angle of the ramp, from 10° to 30° in 5° steps", dv="time for the trolley to travel 1.20 m down the ramp",
 c1="the same trolley and mass, so the forces on it do not change", c2="the same start and finish lines 1.20 m apart on the ramp, marked with tape and released from rest each time", eq="stopwatch (or light gates), protractor, metre rule, ramp and trolley",
 steps="Set the ramp to 10° using the protractor, release the trolley from rest at the start line, time it to the finish line, repeat three times, then increase the angle by 5° and repeat.",
 proc=dict(r=2, kind="speed", qty="the average speed of the trolley", dist=1.20, sunit="m/s"),
 shape="the time decreases by smaller and smaller amounts as the angle increases, so the relationship is not linear",
 valid=("Timing by hand adds a reaction-time error of about 0.1 to 0.2 s, which is large compared with the shortest times","so the differences between trials, and between angles, may partly be timing error rather than a real effect"),
 concl=("As the angle of the ramp increases, the time taken to travel 1.20 m decreases (the average speed increases)","a steeper ramp gives a larger component of weight down the slope, so a larger resultant force and acceleration"),
 weak="reaction time in starting and stopping the stopwatch, and the angle set by eye", fix="use two light gates connected to a data logger to time the trolley and measure the angle with a digital angle gauge", why="this removes human reaction time and gives more precise values",
 impl=("Steep slopes make vehicles speed up more quickly","so road designers add escape ramps and speed limits on steep hills to prevent accidents."))

add(topic="Forces and motion", diff="EASY", dec=1, noise=0.12, ab=True,
 intro="A museum is building a pendulum clock and Ravi tests how the length of a pendulum affects its swing. He measures the time for 10 complete swings of a small bob on a string for five lengths, repeating each three times. The bob is released from a small angle (about 10°) each time.",
 ivn="Length of pendulum", ivu="cm", xs=[20,40,60,80,100], dvn="Time for 10 swings", dvu="s",
 f=lambda x: 10*2*math.pi*math.sqrt(x/100/g),
 iv="length of the pendulum, from 20 to 100 cm in 20 cm steps", dv="time for 10 complete swings",
 c1="the mass of the bob, by using the same bob each time", c2="the release angle (about 10°), measured with a protractor, so that the swing is small and equal each time", eq="stopwatch, metre rule, string, bob, stand and clamp, protractor",
 steps="Set the string to 20 cm from the pivot to the centre of the bob, pull it aside by 10°, release it and time 10 swings, repeat three times, then increase the length by 20 cm and repeat.",
 proc=dict(r=2, kind="period", n=10),
 shape="the time increases as the length increases, but doubling the length does not double the time",
 valid=("Timing 10 swings by hand and starting the clock at the extreme of the swing makes it difficult to judge the start and end points","this could add an error of about 0.2 s to each time and affect the accuracy of the means"),
 concl=("The time for 10 swings, and so the period, increases as the length of the pendulum increases, but not in direct proportion","the period depends on the square root of the length (T = 2π√(L/g)), so a longer pendulum swings more slowly"),
 weak="timing from the end of the swing by eye, and measuring the length to the top of the bob instead of the centre", fix="start timing as the bob passes the centre of its swing using a fiducial marker, and time 20 swings", why="the bob moves fastest at the centre so the instant is clearer, and timing more swings lowers the percentage error",
 impl=("Accurate timing is needed for clocks","so mechanical clock makers adjust a pendulum's length precisely to keep correct time and the knowledge helps people keep time without electricity."))

add(topic="Forces and motion", diff="EASY", dec=1, noise=0.12, ab=False,
 intro="A mountain-bike company tests a spring in its suspension. Fatima hangs different masses from a vertical spring and measures how far the spring stretches (its extension) beyond its natural length. She repeats each measurement three times to check consistency. Take g = 9.8 N/kg.",
 ivn="Mass hung on spring", ivu="kg", xs=[0.10,0.20,0.30,0.40,0.50], dvn="Extension", dvu="cm",
 f=lambda x: x*g/25*100,
 iv="mass hung on the spring, from 0.10 to 0.50 kg in 0.10 kg steps", dv="extension of the spring",
 c1="the same spring, so it has the same stiffness", c2="the same starting point for measuring the natural length, using the same ruler fixed next to the spring", eq="clamp stand, spring, slotted masses, 0.10 kg hanger, metre rule with mm scale",
 steps="Measure the natural length of the spring, hang 0.10 kg and measure the new length, calculate the extension, repeat three times, then add 0.10 kg each time and repeat up to 0.50 kg.",
 proc=dict(r=2, kind="weight", mu="kg"),
 shape="the extension increases by about the same amount for each extra 0.10 kg, so it is directly proportional to the mass",
 valid=("Reading the spring length from a ruler by eye can give parallax error, and the masses may bounce","so repeated readings differ slightly and the extension may be over- or under-estimated"),
 concl=("The extension of the spring is directly proportional to the mass hung (and so to the force) for this range","the spring obeys Hooke's law: the force is proportional to the extension, F = kx, while the limit of proportionality is not exceeded"),
 weak="parallax error when reading the ruler and the masses oscillating", fix="fix a pointer to the bottom of the spring and read the scale at eye level once the masses have stopped moving", why="this reduces parallax and avoids reading a moving spring",
 impl=("Springs in suspensions and weighing scales rely on a known extension for a given force","so engineers must stay below the limit of proportionality to protect vehicles and users from failures."))

add(topic="Forces and motion", diff="MEDIUM", dec=2, noise=0.03, ab=False,
 intro="Warehouse workers drag crates across a concrete floor, so Sam investigates how the force needed depends on the weight of the crate. He pulls a wooden block, with extra masses added, along a table at steady speed using a newton meter, and records the force three times for each mass. Take g = 9.8 N/kg.",
 ivn="Total mass of block", ivu="kg", xs=[0.20,0.40,0.60,0.80,1.00], dvn="Pulling force", dvu="N",
 f=lambda x: 0.35*x*g,
 iv="total mass of the block plus added masses, from 0.20 to 1.00 kg in 0.20 kg steps", dv="force needed to pull the block at a steady speed",
 c1="the surface of the table and the underside of the block, so the roughness is the same", c2="the speed of pulling, by pulling slowly and steadily at about the same speed with the newton meter horizontal", eq="newton meter (0 to 5 N), wooden block with hook, slotted masses, top-pan balance, table",
 steps="Measure the mass of the block with a balance, attach the newton meter and pull the block at steady speed while reading the force, repeat three times, add 0.20 kg and repeat for each mass.",
 proc=dict(r=2, kind="mu"),
 shape="the pulling force increases by about the same amount for each extra 0.20 kg, so it is directly proportional to the mass",
 valid=("It is difficult to pull at constant speed and keep the newton meter horizontal, and the pointer fluctuates","so the readings vary and may include the larger force needed to start the block moving"),
 concl=("The pulling force is directly proportional to the mass of the block, so the friction force is proportional to the weight pressing on the surface","the friction force depends on the normal reaction force (F = μN), so a heavier block has a larger friction force"),
 weak="the force reading fluctuates while pulling by hand", fix="pull the block with a motor at constant speed and use a force sensor connected to a data logger", why="this gives a constant speed and records the average force more precisely",
 impl=("Friction affects the energy needed to move loads","so reducing friction with wheels or lubricants lowers energy use and fuel costs for transporting goods."))

add(topic="Thermal physics", diff="MEDIUM", dec=1, noise=0.4, ab=False, absn=True,
 intro="A cafe chain tests how well fabric wrapped around a cup keeps coffee hot. Mei pours 200 mL of water at 80 °C into a paper cup wrapped in different numbers of layers of felt cloth, then measures its temperature after 10 minutes. Room temperature stays at 20 °C. She repeats each test three times.",
 ivn="Number of layers of felt", ivu="", xs=[0,1,2,3,4], dvn="Temperature after 10 min", dvu="°C",
 f=lambda x: 20+60*math.exp(-0.060/(1+0.5*x)*10),
 iv="number of layers of felt, from 0 to 4", dv="temperature of the water after 10 minutes",
 c1="the starting temperature of the water, heated to exactly 80 °C in a kettle with a thermometer", c2="the volume of water (200 mL, measured with a measuring cylinder) and the same type of cup", eq="digital thermometer, kettle, measuring cylinder, felt, paper cups, stopwatch",
 steps="Wrap the cup in 0 layers, pour in 200 mL of water at 80 °C, start the stopwatch, record the temperature after 10 minutes, repeat three times, then add one more layer and repeat.",
 proc=dict(r=2, kind="fall", start=80),
 shape="the temperature after 10 minutes rises with more layers, but each extra layer adds less than the one before",
 valid=("The water starts at slightly different temperatures and room temperature may change","so the temperature falls are not strictly comparable between trials, which limits validity"),
 concl=("Adding more layers of felt keeps the water hotter: the final temperature increases with the number of layers, with diminishing returns","felt traps air, a poor conductor, so less thermal energy is transferred to the surroundings"),
 weak="the cups have no lids, so energy is lost by evaporation and convection from the top surface", fix="fit an identical lid on each cup with a small hole for the thermometer", why="this reduces unwanted heat loss from the top so the effect of the layers is clearer",
 impl=("Insulating materials reduce the energy needed to keep things warm","so better insulation lowers energy use, fuel costs and carbon emissions from heating homes and buildings."))

add(topic="Waves, light and sound", diff="HARD", dec=1, noise=0.03, ab=False, rel=True,
 intro="A photographer wants to know how a lamp's brightness changes with distance. Carlos places a lamp in a dark room and measures the light intensity with a lux meter at five distances from the lamp. He takes three readings at each distance. The lamp is a small LED that acts like a point source.",
 ivn="Distance from lamp", ivu="cm", xs=[20,40,60,80,100], dvn="Light intensity", dvu="lux",
 f=lambda x: 48000/x**2,
 iv="distance between the lamp and the lux meter, from 20 to 100 cm in 20 cm steps", dv="light intensity measured by the lux meter",
 c1="the same lamp at the same brightness setting, left on for a few minutes to stabilise", c2="darkness in the room (curtains closed and other lights off) to avoid stray light", eq="lux meter, LED lamp, metre rule, bench",
 steps="Place the lux meter 20 cm from the lamp facing it, record the reading, repeat three times, move the meter back by 20 cm each time and repeat up to 100 cm.",
 proc=dict(r=1, kind="isq"),
 shape="the intensity falls rapidly at first and then more slowly: doubling the distance from 20 cm to 40 cm reduces it to about a quarter",
 valid=("Stray light from the room and the lux meter not pointing directly at the lamp add to the readings, especially at large distances where the readings are small","so the low values are affected most by errors, reducing validity"),
 concl=("The light intensity is inversely proportional to the square of the distance from the lamp (an inverse square law)","light spreads out over an area that increases with the square of the distance, so the same energy is shared over a larger area"),
 weak="stray light and small readings at large distances, so the percentage error is large", fix="blackout the room fully and use a lux meter with a more sensitive range, shielding it with a tube", why="this reduces background light and improves the precision of small readings",
 impl=("Lighting must be designed so enough light reaches the working area","so choosing lamp positions carefully avoids wasting electricity and reduces light pollution outdoors."))

add(topic="Electricity and magnetism", diff="MEDIUM", dec=3, noise=0.02, ab=False,
 intro="An engineer is choosing lengths of nichrome heating wire. Bola connects different lengths of the same nichrome wire to a 1.50 V cell in series with an ammeter, and records the current three times for each length. She keeps the wire at room temperature by switching the circuit off between readings.",
 ivn="Length of wire", ivu="m", xs=[0.20,0.40,0.60,0.80,1.00], dvn="Current", dvu="A",
 f=lambda x: 1.5/(15.6*x),
 iv="length of nichrome wire, from 0.20 to 1.00 m in 0.20 m steps", dv="current through the wire (at a constant p.d. of 1.50 V)",
 c1="the material and diameter of the wire, using the same reel of wire", c2="the potential difference (1.50 V cell) and the wire temperature, by switching off between readings", eq="1.50 V cell, ammeter, voltmeter, nichrome wire on a metre rule, crocodile clips, switch",
 steps="Connect the cell, switch and ammeter in series with 0.20 m of wire, close the switch, record the current, switch off, repeat three times, then increase the length by 0.20 m each time and repeat.",
 proc=dict(r=2, kind="res", v=1.50),
 shape="the current decreases as the length increases; doubling the length roughly halves the current",
 valid=("The crocodile clips make poor contact so there is extra contact resistance, and the wire warms up","these errors add resistance that is the same at each length, so they matter most for short wires and can change the proportionality"),
 concl=("The current is inversely proportional to the length of wire, so the resistance is directly proportional to the length","a longer wire gives more collisions between charge carriers and the lattice ions, increasing resistance (R = V ÷ I)"),
 weak="poor contact at the crocodile clips and heating of the wire", fix="use a low current, switch off between readings and use clean, firmly tightened connectors or a 4-wire method", why="this reduces the contact resistance and the temperature rise, which would otherwise raise the resistance",
 impl=("Heating elements in toasters and heaters use long thin resistance wire","so choosing the right length controls the energy transferred and reduces fire risk and wasted electricity."))

add(topic="Electricity and magnetism", diff="HARD", dec=3, noise=0.02, ab=False,
 intro="An electrical technician wants to know whether a filament lamp obeys Ohm's law. Ken connects a 6 V filament lamp in series with an ammeter and a variable power supply, and measures the current at different potential differences. He records three readings at each setting.",
 ivn="Potential difference", ivu="V", xs=[1.0,2.0,3.0,4.0,5.0], dvn="Current", dvu="A",
 f=lambda x: 0.08*x**0.6,
 iv="potential difference across the lamp, from 1.0 to 5.0 V in 1.0 V steps", dv="current through the lamp",
 c1="the same lamp throughout, so the filament material and length are the same", c2="the room temperature and the waiting time at each setting (10 s), with the supply switched off in between", eq="variable DC power supply (0 to 6 V), ammeter, voltmeter, 6 V filament lamp, switch, leads",
 steps="Connect the lamp in series with the ammeter and the supply, with the voltmeter across the lamp, set 1.0 V, record the current after 10 s, repeat three times, then increase by 1.0 V up to 5.0 V.",
 proc=dict(r=3, kind="res2", dec=1),
 shape="the current increases as the potential difference increases, but by smaller and smaller amounts, so the graph curves and is not a straight line through the origin",
 valid=("Each reading was taken at a different filament temperature because the lamp warms up as the voltage rises","the data show how the lamp behaves, but the resistance changes at every setting, so comparing results with a fixed-resistor law is not valid"),
 concl=("The current is not proportional to the potential difference, so the filament lamp does not obey Ohm's law","as the current rises, the filament gets hotter, its ions vibrate more and its resistance increases"),
 weak="meter readings fluctuate as the filament heats and cools", fix="wait the same time at each setting and use digital meters with a data logger", why="this makes the readings steadier and more comparable",
 impl=("Filament lamps convert much energy into thermal energy","so replacing them with LEDs saves electricity, reduces bills and cuts carbon dioxide emissions."))

add(topic="Energy and work", diff="EASY", dec=0, noise=0.02, ab=False,
 intro="A school wants to know where to place solar panels on its roof. Layla shines a lamp on a small solar cell connected to a 1.50 V circuit and measures the current produced as she tilts the cell away from the lamp. The angle is measured between the cell's normal and the light. She takes three readings at each angle.",
 ivn="Angle of tilt", ivu="°", xs=[0,15,30,45,60], dvn="Current", dvu="mA",
 f=lambda x: 240*math.cos(math.radians(x)),
 iv="angle of tilt of the solar cell, from 0° to 60° in 15° steps", dv="current produced by the solar cell",
 c1="the distance from the lamp to the cell, fixed with a ruler", c2="the brightness of the lamp and the amount of other light in the room", eq="solar cell, lamp, ammeter, protractor, ruler, leads",
 steps="Face the cell directly at the lamp 30 cm away (0°), record the current, repeat three times, tilt the cell by 15° using the protractor and repeat up to 60°.",
 proc=dict(r=2, kind="power", v=1.50),
 shape="the current falls as the angle increases, by larger amounts at the bigger angles",
 valid=("The tilt angle is set by hand with a protractor and the centre of the cell may move when tilted, which changes its distance from the lamp","so the readings may not show the effect of the angle alone"),
 concl=("The current (and power output) of the solar cell decreases as the cell is tilted away from the light","a tilted cell intercepts less of the light beam, so less energy reaches its surface"),
 weak="the distance from the lamp to the cell changes when the cell is tilted", fix="mount the cell on a rotating holder with its centre fixed at the same distance from the lamp", why="this keeps distance constant so only the angle affects the output",
 impl=("Solar panels give most power when pointing at the Sun","so tilting or tracking panels can increase renewable electricity and reduce the use of fossil fuels."))

add(topic="Waves, light and sound", diff="HARD", dec=2, noise=0.03, ab=False,
 intro="Coastal engineers study how fast water waves travel in shallow water. Hiro makes a single wave pulse in a ripple tank with a plastic block and times how long it takes to travel 0.60 m along the tank, for different water depths. He repeats each depth three times.",
 ivn="Depth of water", ivu="cm", xs=[1,2,3,4,5], dvn="Time to travel 0.60 m", dvu="s",
 f=lambda x: 0.60/math.sqrt(g*x/100),
 iv="depth of water in the tank, from 1 to 5 cm in 1 cm steps", dv="time for the pulse to travel 0.60 m",
 c1="the size of the pulse, using the same block dropped from the same height", c2="the distance travelled (0.60 m), marked on the tank before starting", eq="ripple tank, ruler, plastic block, stopwatch (or video), water, depth gauge",
 steps="Fill the tank to 1 cm, drop the block at one end, time the pulse over the marked 0.60 m, repeat three times, then increase the depth by 1 cm and repeat up to 5 cm.",
 proc=dict(r=2, kind="speed", dist=0.60, sunit="m/s"),
 shape="the time decreases as the depth increases, so the waves travel faster in deeper water, though the changes get smaller",
 valid=("The pulse is difficult to follow by eye and it is not clear when it reaches the mark, so times may have an error of about 0.1 s","this is large compared with the differences between the deeper trials, reducing the validity of the comparison"),
 concl=("Water waves travel faster as the water gets deeper (the time over 0.60 m decreases)","in shallow water the wave speed depends on the depth, v = √(gd), so deeper water gives a higher speed"),
 weak="judging the position of the pulse by eye and timing with a stopwatch", fix="film the tank from above with a phone at 120 frames per second against a ruler and measure the time frame by frame", why="this gives a time precise to about 0.01 s",
 impl=("Wave speed changes with depth, so waves slow and rise near beaches","so engineers use this knowledge to design sea defences and to predict tsunamis to protect coastal communities."))

add(topic="Waves, light and sound", diff="MEDIUM", dec=0, noise=0.015, ab=False,
 intro="A guitar maker investigates how the length of a vibrating string affects the note it produces. Dina plucks a steel string held at a fixed tension, changes the length of the vibrating section with a movable bridge, and measures the frequency three times with a phone frequency-analyser app.",
 ivn="Length of string", ivu="m", xs=[0.30,0.40,0.50,0.60,0.70], dvn="Frequency", dvu="Hz",
 f=lambda x: 160/(2*x),
 iv="length of the vibrating string, from 0.30 to 0.70 m in 0.10 m steps", dv="frequency of the note produced",
 c1="the tension in the string, by hanging the same mass from one end", c2="the string (type and thickness) and the way it is plucked, at the same place and with the same force", eq="string with movable bridge, hanging mass, metre rule, phone frequency app",
 steps="Set the vibrating length to 0.30 m, pluck the string, record the frequency from the app, repeat three times, and move the bridge by 0.10 m for each new length up to 0.70 m.",
 proc=dict(r=2, kind="wavespeed", L=0.50),
 shape="the frequency decreases as the length increases; doubling the length roughly halves the frequency",
 valid=("Background noise and the pluck strength change the frequency the app detects, and the length is hard to read to the nearest mm","the frequencies at the longer lengths are the least precise and might not represent the string alone"),
 concl=("The frequency is inversely proportional to the length of the string","a longer string has a longer wavelength for its fundamental note, and with a fixed wave speed, frequency = speed ÷ wavelength decreases"),
 weak="background noise and the app mistaking overtones for the main note", fix="work in a quiet room and use a tuner clipped to the instrument, or an oscilloscope, to read the fundamental frequency", why="this isolates the string's fundamental note",
 impl=("Different frequencies create different pitches","so understanding string length helps instrument makers build instruments, and also supports hearing protection by understanding how pitch and vibration relate."))

add(topic="Waves, light and sound", diff="MEDIUM", dec=1, noise=0.6, ab=True, absn=True,
 intro="Optical engineers design lenses and glass. Jay shines a ray from a ray box into a semicircular glass block and measures the angle of refraction for different angles of incidence, both measured from the normal. He repeats each measurement three times with the block in the same place.",
 ivn="Angle of incidence i", ivu="°", xs=[20,30,40,50,60], dvn="Angle of refraction r", dvu="°",
 f=lambda x: math.degrees(math.asin(math.sin(math.radians(x))/1.50)),
 iv="angle of incidence, from 20° to 60° in 10° steps", dv="angle of refraction in the glass",
 c1="the glass block and the point where the ray enters it, kept in place by drawing round it", c2="the ray box and the thickness of the beam, using a narrow slit", eq="ray box, semicircular glass block, protractor, white paper, pencil, ruler",
 steps="Draw the outline of the block, aim the ray at the centre of the flat face with i = 20°, mark the emerging ray and measure r, repeat three times, then increase i by 10° each time up to 60°.",
 proc=dict(r=2, kind="index"),
 shape="the angle of refraction increases as the angle of incidence increases, but it is always smaller than i, and not in direct proportion",
 valid=("The ray is a thick line and the protractor can only be read to the nearest degree, so angles could be 1° or 2° out","the percentage error is larger for small angles, so the results at 20° are less accurate"),
 concl=("The angle of refraction increases with the angle of incidence, but sin i ÷ sin r is constant, so the two angles are not directly proportional","light slows down and bends towards the normal on entering glass, and this ratio is the refractive index of the glass"),
 weak="a thick ray and reading small angles from the protractor", fix="use a laser pointer (class 2) or a very narrow slit and mark points far from the block", why="this reduces the uncertainty in each angle",
 impl=("Refractive index decides how glass bends light","so designers of lenses for glasses and cameras and optical fibres can correct vision and carry internet signals."))

add(topic="Waves, light and sound", diff="HARD", dec=1, noise=0.5, ab=False, absn=True,
 intro="A student studies how a convex lens makes an image. She places a bright object in front of a convex lens, and moves a screen until the image is sharp, then measures the image distance. She changes the object distance and repeats three times, noting the distance of the sharp image each time.",
 ivn="Object distance u", ivu="cm", xs=[15,20,25,30,40], dvn="Image distance v", dvu="cm",
 f=lambda x: x*10/(x-10),
 iv="object distance, from 15 to 40 cm", dv="image distance (distance from lens to a sharp image on the screen)",
 c1="the lens used (the same convex lens, kept upright and in the same position)", c2="the brightness and size of the object, so the image is equally clear", eq="convex lens, illuminated object, screen, metre rule, optical bench or holders",
 steps="Place the object 15 cm from the lens, move the screen until the image is sharp, measure the image distance, repeat three times, then move the object to each new distance and repeat.",
 proc=dict(r=2, kind="focal"),
 shape="the image distance decreases as the object distance increases, getting closer to a limiting value of about 10 cm",
 valid=("It is hard to judge when the image is sharpest because there is a range of screen positions that look in focus","this gives a spread of about 1 cm in the image distance, which affects the reliability of each reading"),
 concl=("As the object is moved further from the lens, the image distance decreases and tends towards the focal length","the lens equation 1/u + 1/v = 1/f applies, so the image forms closer to the focal point as u increases"),
 weak="judging the sharpest image by eye and measuring from the side of the lens holder rather than the lens centre", fix="mark the lens centre, and move the screen slowly both ways to find the middle of the sharp range", why="this reduces the uncertainty in v and in the position of the lens",
 impl=("Lenses form images in cameras, telescopes and glasses","so using the lens equation helps opticians design glasses and also affordable glasses that improve people's learning and work."))

add(topic="Thermal physics", diff="HARD", dec=1, noise=0.15, ab=False,
 intro="A scientist wants to find the specific heat capacity of water. Ola heats 0.200 kg of water in an insulated beaker with a 50 W immersion heater and records the temperature rise after each minute. The water was stirred and the same starting temperature was used for all three runs.",
 ivn="Heating time", ivu="min", xs=[1,2,3,4,5], dvn="Temperature rise", dvu="°C",
 f=lambda x: 0.92*50*60*x/(0.2*4180),
 iv="time for which the water is heated, from 1 to 5 minutes", dv="temperature rise of the water",
 c1="the mass of water (0.200 kg, measured on a balance)", c2="the power of the heater (50 W) and the starting temperature of the water, by using fresh water at room temperature", eq="50 W immersion heater, power supply, 0.200 kg water, insulated beaker with lid, digital thermometer, stopwatch, balance",
 steps="Measure the water in the beaker, record its starting temperature, switch on the heater and the stopwatch, stir and record the temperature each minute for 5 minutes, repeat the whole run three times.",
 proc=dict(r=3, kind="shc", P=50, m=0.200),
 shape="the temperature rise increases by about the same amount every minute, so it is directly proportional to the heating time",
 valid=("Not all the energy from the heater warms the water; some is lost to the beaker, thermometer and the air","so the temperature rise is smaller than expected, making the calculated specific heat capacity too large and the data less valid"),
 concl=("The temperature rise is directly proportional to the heating time, so the water gains thermal energy at a steady rate","energy supplied = power × time, and ΔT = E ÷ (mc), so for a constant power the temperature rises steadily"),
 weak="thermal energy is lost from the beaker to the surroundings, which was not included", fix="add a lid, use a lagged (insulated) beaker and stir, or correct for losses with a cooling curve", why="this reduces energy losses so more of the electrical energy warms the water",
 impl=("Water has a high specific heat capacity","so it is used in heating systems and car cooling systems, where it can carry a lot of energy, and seas moderate climates for coastal communities."))

add(topic="Energy and work", diff="EASY", dec=1, noise=1.0, ab=False,
 intro="A sports-equipment company tests how well a basketball bounces. Liam drops a ball from different heights onto a hard floor and uses a phone video with a vertical metre rule to find the rebound height. He measures each rebound three times. The ball and floor remain the same throughout.",
 ivn="Drop height", ivu="cm", xs=[40,60,80,100,120], dvn="Rebound height", dvu="cm",
 f=lambda x: 0.64*x,
 iv="drop height of the ball, from 40 to 120 cm in 20 cm steps", dv="rebound height of the ball",
 c1="the ball, by using the same ball at the same air pressure", c2="the floor surface, so the energy lost on impact is the same each time", eq="basketball, metre rule fixed vertically, phone camera or video, hard floor",
 steps="Hold the ball with its bottom at 40 cm on the rule and drop it, record the top of the first rebound from the video, repeat three times, then increase the drop height by 20 cm and repeat.",
 proc=dict(r=2, kind="pct"),
 shape="the rebound height increases in proportion to the drop height, with each extra 20 cm of drop adding about 13 cm of rebound",
 valid=("Reading the top of the rebound from the video by eye has an uncertainty of a few cm, and the ball may not be dropped exactly vertically","so the variation between trials is partly due to measurement rather than a real change"),
 concl=("The rebound height is directly proportional to the drop height, with the ball rebounding to about 64% of its drop height","some kinetic energy is transferred to thermal energy and sound at impact, so the ball cannot rebound to its original height"),
 weak="reading the rebound height by eye from the rule", fix="use a high-frame-rate video with a clear scale, or a motion sensor positioned above the ball", why="this gives more accurate and repeatable height readings",
 impl=("Energy is not all returned by bouncing objects","so choosing materials that return more energy, like those in running shoes or sports surfaces, can improve performance and reduce injury risk."))

add(topic="Energy and work", diff="HARD", dec=2, noise=0.02, ab=False,
 intro="Roller-coaster designers check how the height of a drop affects the speed at the bottom. Tom releases a 0.50 kg trolley from different heights on a curved track and uses a light gate at the bottom to measure its speed. He repeats each release three times.",
 ivn="Release height", ivu="cm", xs=[5,10,15,20,25], dvn="Speed at bottom", dvu="m/s",
 f=lambda x: math.sqrt(2*g*x/100*0.85),
 iv="release height above the light gate, from 5 to 25 cm in 5 cm steps", dv="speed of the trolley at the bottom",
 c1="the mass of the trolley (0.50 kg), by always using the same trolley", c2="the track and the release (let go from rest at the marked height), so the same friction acts", eq="curved track, 0.50 kg trolley with card, light gate and timer, metre rule, stand",
 steps="Release the trolley from rest at 5 cm above the light gate, record the speed from the light gate, repeat three times, then increase the release height by 5 cm each time up to 25 cm.",
 proc=dict(r=3, kind="ke", m=0.50),
 shape="the speed increases as the height increases, but by smaller amounts; it is not directly proportional to the height",
 valid=("The release height is judged by eye and the trolley may be pushed when released, and the card length changes the average speed measured","so the speeds could be consistently too high or low, reducing validity"),
 concl=("The speed at the bottom increases with release height, but not proportionally; the speed squared is proportional to the height","gravitational potential energy mgh is transferred to kinetic energy ½mv², so v² ∝ h, with some energy lost to friction"),
 weak="friction and air resistance mean some energy is not transferred to kinetic energy", fix="use a smoother track and a smaller, streamlined trolley, and compare the kinetic energy gained with the potential energy lost", why="this reduces energy losses and lets the student check the efficiency",
 impl=("Designers of rides use energy conversion to control speeds","so understanding it means that rides can be made fun and safe, with brakes designed for the speeds reached."))

add(topic="Forces and motion", diff="MEDIUM", dec=1, noise=0.3, ab=False,
 intro="Car designers use crumple zones to make crashes safer. Chidi models one by firing a 0.050 kg toy car at 4.0 m/s into foam blocks of different thickness and uses a sensor to measure the time for which the car is in contact with the foam as it comes to rest. He repeats each test three times.",
 ivn="Foam thickness", ivu="mm", xs=[5,10,15,20,25], dvn="Contact time", dvu="ms",
 f=lambda x: 3+0.6*x,
 iv="thickness of the foam block, from 5 to 25 mm in 5 mm steps", dv="time for which the car is in contact with the foam",
 c1="the speed of the car, by launching it from the same spring launcher compressed by the same amount", c2="the mass of the car and the type and density of the foam", eq="toy car with launcher, foam blocks, light gate or force sensor connected to a data logger, balance, ruler",
 steps="Fire the car at the 5 mm block, record the contact time from the logger, repeat three times, and change to the next thickness up to 25 mm.",
 proc=dict(r=2, kind="force", m=0.050, v=4.0),
 shape="the contact time increases by about the same amount, about 3 ms, for each additional 5 mm of foam, so the relationship is linear",
 valid=("The launch speed from the spring can vary slightly, and the foam is crushed a little more each time it is reused","these changes affect the contact time, so they can make a difference to the results which is not due to the thickness"),
 concl=("A thicker foam block increases the contact time, so the average force on the car is reduced","force = change in momentum ÷ time, so for the same change in momentum a longer stopping time means a smaller force"),
 weak="the foam blocks are reused and get compressed, so they change", fix="use a fresh foam block for each trial and measure the car's speed with a light gate before impact", why="this keeps the foam's condition and the launch speed constant",
 impl=("Longer stopping times reduce the force on passengers","so crumple zones and padded helmets reduce injuries and save lives, although they increase the repair cost of vehicles."))

add(topic="Forces and motion", diff="MEDIUM", dec=2, noise=0.03, ab=False,
 intro="Emergency teams drop supplies using parachutes. Anya makes parachutes from different-sized squares of plastic, each carrying the same 20 g mass, and times how long each takes to fall 2.0 m from a balcony. She repeats each size three times, in still air.",
 ivn="Area of parachute", ivu="cm²", xs=[100,200,300,400,500], dvn="Fall time over 2.0 m", dvu="s",
 f=lambda x: 0.625*math.sqrt(x/100),
 iv="area of the parachute canopy, from 100 to 500 cm² in 100 cm² steps", dv="time to fall 2.0 m",
 c1="the mass attached (20 g), so the weight pulling down is the same", c2="the drop height (2.0 m, from the same point) and the way the parachute is released", eq="plastic sheet, scissors, string, 20 g mass, metre rule, stopwatch (or video)",
 steps="Cut a 100 cm² canopy, attach the 20 g mass with strings, drop it from 2.0 m, time the fall, repeat three times, then cut larger canopies in 100 cm² steps and repeat.",
 proc=dict(r=2, kind="speed", dist=2.0, sunit="m/s"),
 shape="the fall time increases as the area increases, but by smaller amounts each time",
 valid=("Starting and stopping the stopwatch by hand and air movements from the balcony change the times, and the parachute does not always open fully","so some trials are unreliable and the differences between areas might be exaggerated or hidden"),
 concl=("A larger parachute takes longer to fall (slower speed), so a larger area increases the air resistance","the larger area pushes more air aside, so the drag force is greater and balances the weight at a lower terminal speed"),
 weak="uneven opening of the canopy and air currents", fix="test indoors in a stairwell with no draughts and check that the canopy opens fully before the timing starts", why="this removes variables that change the drag force",
 impl=("Larger parachutes land loads more gently","so aid agencies can drop food and medicine safely to remote or disaster areas without damage, though larger chutes cost more and carry less cargo."))

add(topic="Energy and work", diff="MEDIUM", dec=1, noise=0.12, ab=False,
 intro="A crane designer tests a small electric motor. Pia uses it to lift different loads through 1.00 m and times the lift with a stopwatch. The motor is run from the same power supply each time. She repeats each load three times. Take g = 9.8 N/kg.",
 ivn="Load", ivu="kg", xs=[0.10,0.20,0.30,0.40,0.50], dvn="Time to lift 1.00 m", dvu="s",
 f=lambda x: x*g*1.0/0.35,
 iv="mass of the load lifted, from 0.10 to 0.50 kg in 0.10 kg steps", dv="time taken to lift the load through 1.00 m",
 c1="the voltage of the power supply (e.g. 6.0 V), checked on a voltmeter", c2="the height lifted (1.00 m, measured with a metre rule)", eq="small motor with pulley, power supply, slotted masses, string, metre rule, stopwatch",
 steps="Attach the 0.10 kg load, mark a 1.00 m lift, switch on the motor and time the lift, repeat three times, then increase the load by 0.10 kg and repeat.",
 proc=dict(r=2, kind="uspower", h=1.00),
 shape="the time increases by about the same amount for every 0.10 kg, so the time is directly proportional to the load",
 valid=("Starting and stopping the timer when the load passes the marks by eye adds error, and the motor may slow as its battery or supply drops","so the time is not always the same for the same load, reducing the reliability"),
 concl=("The time to lift 1.00 m is directly proportional to the load, so the useful power of the motor is constant","work done = mgh, so the time = work ÷ power and for constant useful power it increases in proportion to the load"),
 weak="timing by hand and not measuring the motor's input power", fix="use a data logger with a height sensor and measure the voltage and current to calculate the efficiency", why="this improves the accuracy of time and enables the efficiency to be calculated",
 impl=("Efficient motors lift loads using less electrical energy","so more efficient lifts, cranes and conveyor belts reduce running costs and electricity demand."))

add(topic="Electricity and magnetism", diff="EASY", dec=0, noise=0.5, ab=False, ints=True,
 intro="A recycling centre uses electromagnets to lift steel cans. Ali makes an electromagnet by winding insulated wire around an iron nail and connects it to a 3.0 V supply. He counts how many steel paper clips the nail picks up for different numbers of turns, repeating each count three times.",
 ivn="Number of turns", ivu="", xs=[20,40,60,80,100], dvn="Paper clips lifted", dvu="",
 f=lambda x: 0.25*x,
 iv="number of turns of wire on the nail, from 20 to 100 in steps of 20", dv="number of paper clips picked up",
 c1="the current, by using the same 3.0 V supply and checking with an ammeter", c2="the core (the same iron nail) and the paper clips, which have the same size and mass", eq="iron nail, insulated wire, 3.0 V supply, ammeter, paper clips, switch",
 steps="Wind 20 turns of wire around the nail, switch on, dip the nail into a pile of clips and count those lifted, repeat three times, then add 20 more turns each time up to 100.",
 proc=dict(r=2, kind="meanonly"),
 shape="the number of paper clips increases by about 5 for every extra 20 turns, so it is directly proportional to the number of turns",
 valid=("The paper clips cling in different ways and the nail picks up different numbers on each dip, and the wire heats up and the current falls","the readings vary between repeats, so the effect of the turns is partly hidden"),
 concl=("The more turns of wire, the stronger the electromagnet, so more paper clips are lifted; the numbers are roughly proportional","each turn adds to the magnetic field, so the total field strength rises with the number of turns"),
 weak="counting whole clips is not very precise and the coil gets hot, so the current drops", fix="measure the mass of pins lifted with a balance and switch the supply off between trials", why="this gives a more precise measure and keeps the current constant",
 impl=("Electromagnets can be switched on and off","so scrapyards sort and lift steel, reducing waste through recycling, although they use electricity."))

add(topic="Electricity and magnetism", diff="HARD", dec=2, noise=0.04, ab=False,
 intro="A technician tests a model transformer. The primary coil has 100 turns and is connected to a 6.0 V alternating supply. Ming changes the number of turns on the secondary coil and measures the secondary potential difference with a voltmeter, three times for each number of turns, using the same iron core.",
 ivn="Number of secondary turns", ivu="", xs=[50,100,150,200,250], dvn="Secondary p.d.", dvu="V",
 f=lambda x: 0.92*6.0*x/100,
 iv="number of turns on the secondary coil, from 50 to 250 in steps of 50", dv="potential difference across the secondary coil",
 c1="the number of turns on the primary coil (100) and its alternating supply (6.0 V)", c2="the iron core and the way the coils are wound, so the same amount of flux links the coils", eq="demountable transformer with iron core, coils, AC supply, AC voltmeter, leads",
 steps="Wind 100 turns on the primary and 50 on the secondary, switch on the 6.0 V AC supply, read the secondary p.d., repeat three times, then add 50 turns each time up to 250.",
 proc=dict(r=3, kind="ratio", Np=100, Vp=6.0),
 shape="the secondary p.d. increases by about the same amount for each extra 50 turns, so it is directly proportional to the number of turns",
 valid=("The core is not a closed loop and the coils are loosely wound, so some magnetic flux leaks, and meters fluctuate","the output is a little lower than expected for ideal transformers, but this effect is similar for every set of turns"),
 concl=("The secondary p.d. is directly proportional to the number of turns on the secondary coil","the alternating current in the primary creates a changing magnetic field in the core, which induces a p.d. in the secondary coil, giving Vs ÷ Vp = Ns ÷ Np"),
 weak="flux leakage, heating of the coils and loose coils", fix="use a closed laminated iron core, wind the coils tightly on top of each other and use a larger number of turns", why="this reduces flux leakage and eddy current heating, so the output is closer to the ideal value",
 impl=("Transformers step voltage up for transmission and down for homes","so high-voltage transmission reduces energy lost as heat in cables, saving fuel and helping reduce emissions."))

add(topic="Electricity and magnetism", diff="HARD", dec=0, noise=0.03, ab=False,
 intro="A student investigates how a falling magnet generates electricity. She drops a small magnet through a coil from different heights above the coil, and records the peak potential difference with a data logger. She repeats each drop three times, always dropping the same magnet through the same coil.",
 ivn="Drop height above coil", ivu="cm", xs=[10,20,30,40,50], dvn="Peak p.d.", dvu="mV",
 f=lambda x: 85*math.sqrt(2*g*x/100),
 iv="height from which the magnet is dropped above the coil, from 10 to 50 cm in 10 cm steps", dv="peak potential difference induced in the coil",
 c1="the magnet (the same bar magnet) and the same orientation (north pole first)", c2="the coil (same number of turns) and the way the magnet is dropped, through a clear tube so it falls straight", eq="coil, bar magnet, plastic tube, data logger with voltage sensor, metre rule, soft landing pad",
 steps="Hold the magnet 10 cm above the coil in the tube, release it, record the peak p.d. from the logger, repeat three times, then increase the height by 10 cm and repeat up to 50 cm.",
 proc=dict(r=2, kind="vfall"),
 shape="the peak p.d. increases as the drop height increases, but by smaller amounts, so it is not directly proportional to height",
 valid=("The magnet may tilt or touch the sides of the tube, which changes its speed through the coil and so the peak p.d.","this adds scatter to the data and the result might not be due to the height alone"),
 concl=("The peak p.d. increases with drop height, but not in proportion: the p.d. is proportional to the speed of the magnet, which depends on the square root of the height","a faster magnet changes the magnetic flux through the coil more quickly, so a larger p.d. is induced (Faraday's law)"),
 weak="the magnet touches the tube and tilts as it falls", fix="use a wider smooth tube with a guide and release the magnet with a clip to ensure it falls without spinning", why="this makes the speed and orientation reproducible",
 impl=("Electromagnetic induction is how generators make electricity","so understanding it helps design cleaner generators in wind turbines and hydroelectric dams, reducing reliance on fossil fuels."))

add(topic="Atomic physics and space", diff="HARD", dec=0, noise=0.0, ab=False, poisson=True,
 intro="Hospitals use lead to shield people from gamma rays. In a supervised demonstration, Ibrahim places a sealed gamma source a fixed distance from a Geiger-Müller tube and puts lead sheets of different thickness between them. He counts for one minute at each thickness, three times. The background count in one minute was 24.",
 ivn="Thickness of lead", ivu="mm", xs=[0,5,10,15,20], dvn="Counts in 1 minute", dvu="counts",
 f=lambda x: 24+1800*math.exp(-0.12*x),
 iv="thickness of lead absorber, from 0 to 20 mm in 5 mm steps", dv="counts detected in one minute",
 c1="the distance between the source, absorber and tube, fixed with a clamp", c2="the counting time (1 minute) and the source", eq="sealed gamma source, Geiger-Müller tube and counter, lead sheets, clamp stands, stopwatch, tongs",
 steps="Measure the background count for 1 minute, position the source 10 cm from the tube with no lead, count for 1 minute, repeat three times, insert 5 mm lead, repeat, and continue up to 20 mm. Use tongs and keep the source in its holder.",
 proc=dict(r=2, kind="corr", bg=24),
 shape="the count falls quickly at first and then more slowly as the lead gets thicker, which is a decaying (exponential-like) trend",
 valid=("Radioactive decay is random, so counts vary from minute to minute, especially when the counts are small","the readings for thick lead are close to background, so they are the least reliable and a longer counting time is needed"),
 concl=("The count rate decreases as the thickness of lead increases, and the decrease is not linear","each thickness of lead absorbs the same fraction of the gamma rays, so the count falls by a similar proportion for every equal increase in thickness"),
 weak="short counting time gives a large random uncertainty, and the background count was measured only once", fix="count for 5 minutes at each thickness and measure the background three times", why="this reduces the percentage uncertainty due to random decay",
 impl=("Shielding protects people from ionising radiation","so using enough lead for hospital workers and patients cuts cancer risk, but thick lead is heavy, expensive and toxic and should be recycled carefully."))

add(topic="Atomic physics and space", diff="MEDIUM", dec=0, noise=0.0, ab=False, dice=True,
 intro="To model radioactive decay safely, a class uses 120 dice. All dice are shaken and thrown; any that show a six are removed (they have 'decayed'). The remaining dice are thrown again. The class does the whole experiment three times and records the number of dice left after each throw.",
 ivn="Number of throws", ivu="", xs=[0,1,2,3,4,5], dvn="Dice remaining", dvu="",
 f=lambda x: 120*(5/6)**x,
 iv="number of throws, from 0 to 5", dv="number of dice remaining after each throw",
 c1="the number of dice at the start (120 identical dice)", c2="the method of throwing (shaking in a closed box and tipping onto a tray) and the rule for removing a six", eq="120 identical dice, a box or tray, a table or spreadsheet for recording",
 steps="Shake all 120 dice in the box and tip them onto the tray, remove every six and count the dice left, return the rest to the box and repeat for 5 throws, then repeat the whole experiment twice more.",
 proc=dict(r=3, kind="pctleft", n0=120),
 shape="the number of dice falls by about one sixth of the previous number each throw, so it falls quickly at first and then more slowly",
 valid=("Dice sometimes land on the edge or are miscounted, and the dice count at each throw is small so random variation is large","this scatter shows the decay is random, so a smooth line is not guaranteed for such small numbers of dice"),
 concl=("The number of dice remaining decreases by a constant fraction each throw, so the pattern is exponential decay","each die has a one-in-six chance of decaying per throw, so about one sixth of the remaining dice are removed each time, like the constant probability of decay of a nucleus"),
 weak="small numbers of dice mean large random variation and miscounting errors", fix="use 500 dice or combine the results of many class groups", why="more dice give smoother data closer to the expected decay",
 impl=("Radioactive decay is predicted using half-lives","so this helps decide how long nuclear waste must be stored safely and the dates of archaeological finds."))

add(topic="Atomic physics and space", diff="MEDIUM", dec=1, noise=0.5, ab=False, absn=True,
 intro="Scientists study asteroid impacts on the Moon by making craters in the laboratory. Ife drops a 30 g steel ball from different heights into a tray of fine dry sand with a level surface, and measures the diameter of each crater across two perpendicular directions. She makes three drops at each height, smoothing the sand each time. Take g = 9.8 N/kg.",
 ivn="Drop height", ivu="cm", xs=[20,40,60,80,100], dvn="Crater diameter", dvu="mm",
 f=lambda x: 22*(x/20)**0.25,
 iv="height from which the ball is dropped, from 20 to 100 cm in 20 cm steps", dv="diameter of the crater in the sand",
 c1="the mass and size of the ball (the same 30 g steel ball)", c2="the sand (the same dry sand, levelled and smoothed with a ruler before each drop)", eq="30 g steel ball, tray of fine dry sand, metre rule, ruler or calliper, levelling card",
 steps="Level the sand, drop the ball from 20 cm, measure the diameter of the crater in two directions and average, repeat three times, then increase the height by 20 cm each time and repeat.",
 proc=dict(r=3, kind="impactE", m=0.030),
 shape="the crater diameter increases as the drop height increases, but by smaller and smaller amounts",
 valid=("The sand edge is uneven so it is hard to decide where the crater edge is, and the sand packing changes after each drop","so different trials give different diameters and may not show the effect of height only"),
 concl=("The higher the ball is dropped from, the larger the crater, but the diameter increases only slowly with energy","a higher drop gives the ball more kinetic energy at impact, so more sand is displaced and the crater is wider"),
 weak="deciding the edge of the crater by eye and the sand packing changing", fix="use a fixed sieve to lay down sand evenly each time and photograph the crater with a scale to measure its width", why="this makes the sand identical each time and reduces uncertainty in the edge",
 impl=("Craters show how big impacts affect planets","so studying how energy affects crater size helps scientists estimate the size of past asteroids and plan how to defend Earth from future hazards."))

add(topic="Thermal physics", diff="EASY", dec=2, noise=0.05, ab=False,
 intro="In dry regions, farmers lose water from open storage tanks. To model this, Joy fills circular dishes of different diameters with 100 mL of water, leaves them in the same room for 24 hours, and finds the mass of water lost by evaporation. She repeats each dish three times.",
 ivn="Diameter of dish", ivu="cm", xs=[4,6,8,10,12], dvn="Mass of water lost", dvu="g",
 f=lambda x: 0.04*math.pi*x**2/4,
 iv="diameter of the dish, from 4 to 12 cm in 2 cm steps", dv="mass of water lost in 24 hours",
 c1="the amount of water at the start (100 mL, measured in a measuring cylinder)", c2="the position, temperature and air movement in the room, by leaving all dishes together", eq="five circular dishes, balance (0.01 g), measuring cylinder, ruler, room with steady temperature",
 steps="Measure the mass of each dish with 100 mL of water, leave them for 24 hours, find the mass again and calculate the loss, repeat the test three times for each dish.",
 proc=dict(r=2, kind="perarea"),
 shape="the mass lost increases as the diameter increases, by larger and larger amounts, so it is not directly proportional to the diameter",
 valid=("Dishes with a larger surface area are also shallower or deeper than others, and air movement varies across the room","so the differences in water lost may be caused by factors other than the surface area"),
 concl=("A larger dish loses more water, with the mass lost increasing in proportion to the surface area (diameter squared) of the water","evaporation takes place at the water's surface, so a larger surface lets more particles escape each second"),
 weak="air flow and temperature are not controlled precisely, and the dishes have different depths", fix="keep dishes in a closed cupboard with the same air flow and use water at the same depth in each", why="this isolates surface area as the only change",
 impl=("Surface area controls evaporation losses","so covering or reducing the surface area of reservoirs conserves water in dry regions and supports farmers and communities with scarce water."))

add(topic="Thermal physics", diff="HARD", dec=1, noise=0.3, ab=False,
 intro="A technician measures the energy needed to melt ice. She places crushed ice at 0 °C in a funnel above a measuring beaker with a 60 W immersion heater in the ice. The mass of meltwater collected is measured every minute. A second funnel with no heater collects the water melted by the room. The values given are corrected for this.",
 ivn="Heating time", ivu="min", xs=[1,2,3,4,5], dvn="Mass of ice melted", dvu="g",
 f=lambda x: 0.85*60*60*x/334000*1000,
 iv="heating time, from 1 to 5 minutes", dv="mass of ice melted",
 c1="the power of the heater (60 W) and the starting temperature of the ice (0 °C, crushed ice just melting)", c2="the mass and form of the ice, with the same crushed ice in the same funnel and the room temperature", eq="60 W immersion heater, power supply, funnel, beakers, crushed ice, balance, stopwatch, control funnel without heater",
 steps="Put crushed ice at 0 °C in the funnel with the heater, switch on and start the stopwatch, measure the mass of water collected each minute to 5 minutes, repeat three times, and subtract the mass melted in the control funnel.",
 proc=dict(r=3, kind="latent", P=60),
 shape="the mass of ice melted increases by about the same amount every minute, so it is directly proportional to the heating time",
 valid=("Some of the heater's energy warms the meltwater and the apparatus instead of melting ice, and some water stays on the ice","so the mass collected is too low and the specific latent heat from the data would be too high"),
 concl=("The mass of ice melted is directly proportional to the time the heater is on, so the ice absorbs energy at a steady rate","the energy supplied = power × time, and the energy needed to melt a mass m is E = mL, so the mass melted is proportional to time"),
 weak="some of the water remains on the ice or in the funnel and the heater warms the melted water", fix="drain the funnel for the same time and use a lagged funnel and a lid", why="this means the collected water is a better measure of ice melted and less energy is wasted",
 impl=("Latent heat of fusion shows how much energy ice absorbs","so engineers know how much energy is needed to melt glaciers and sea ice, helping predict the effect of warming on sea levels."))

add(topic="Energy and work", diff="EASY", dec=1, noise=0.8, ab=False,
 intro="A designer compares the shoes used on soft ground. Eli presses a plate with a flat bottom of different areas into a tray of damp sand using a 40 N force, and measures how deep it sinks. Each area is tested three times and the sand is smoothed between tests.",
 ivn="Area of plate", ivu="cm²", xs=[5,10,15,20,25], dvn="Depth sunk", dvu="mm",
 f=lambda x: 300/x,
 iv="area of the plate pressed into the sand, from 5 to 25 cm² in 5 cm² steps", dv="depth to which the plate sinks into the sand",
 c1="the force applied (40 N), by pressing with a mass of 4 kg held steady", c2="the sand (the same damp sand, smoothed and levelled before each trial)", eq="plates of different area, 4 kg mass, tray of damp sand, ruler or depth gauge",
 steps="Smooth the sand, place the 5 cm² plate on it and rest the 4 kg mass on top, measure how deep it sinks, repeat three times, then use larger plates and repeat.",
 proc=dict(r=1, kind="pressure", F=40),
 shape="the depth decreases as the area increases, by smaller and smaller amounts, which suggests an inverse relationship",
 valid=("The sand is not packed exactly the same each time and the depth is measured to the nearest mm, with uncertainty in the sand surface level","so the shallow depths for large plates have a large percentage error"),
 concl=("A larger area gives a shallower depth, so the depth is inversely related to the area","pressure = force ÷ area, so for the same force a larger area gives a smaller pressure and the sand is compressed less"),
 weak="uneven packing of the sand and the mass being dropped on the plate", fix="use a sieve to pour sand the same way, and place the load gently using a guide rod", why="this keeps the force and sand condition constant",
 impl=("Pressure depends on the area in contact","so wide tyres, snowshoes and tracked vehicles let people and machines travel on soft ground without sinking, protecting soil from damage."))

add(topic="Forces and motion", diff="MEDIUM", dec=1, noise=0.5, ab=False,
 intro="A group studies the principle of moments with a metre rule balanced on a pivot at its centre. A 200 g mass is hung at different distances to the left of the pivot, and a 100 g mass is moved to the right until the rule balances. They measure the distance of the 100 g mass from the pivot, three times each. Take g = 9.8 N/kg.",
 ivn="Distance of 200 g mass from pivot", ivu="cm", xs=[10,15,20,25,30], dvn="Distance of 100 g mass from pivot", dvu="cm",
 f=lambda x: 2*x,
 iv="distance of the 200 g mass from the pivot, from 10 to 30 cm in 5 cm steps", dv="distance of the 100 g mass from the pivot when the rule balances",
 c1="the masses (200 g and 100 g), measured with a balance", c2="the pivot at the centre of the rule so the weight of the rule does not create a moment", eq="metre rule, pivot, 200 g and 100 g masses with hangers, balance, clamps",
 steps="Hang the 200 g mass at 10 cm from the pivot, slide the 100 g mass until the rule is level and read its distance, repeat three times, then increase the distance of the 200 g mass by 5 cm and repeat.",
 proc=dict(r=2, kind="moments", m1=0.200, m2=0.100),
 shape="the distance of the 100 g mass increases as the distance of the 200 g mass increases, and is always about double, so the relationship is directly proportional",
 valid=("It is difficult to judge when the rule is exactly level and the string loops slide, so the balance position varies by a few mm","this causes small differences between trials, but does not change the pattern"),
 concl=("The distance of the lighter mass is directly proportional to the distance of the heavier one, so the clockwise and anticlockwise moments are equal at balance","moment = force × distance, so at balance m1 × d1 = m2 × d2, so with a 2:1 mass ratio the distances are in a 1:2 ratio"),
 weak="judging when the rule is level by eye and the string loops sliding", fix="use a spirit level or a pointer against a fixed scale and fix the hangers with tape", why="this makes the balance point more precise",
 impl=("Moments explain levers and cranes","so engineers can design balanced cranes and seesaws that lift heavy loads safely, avoiding collapses and injuries."))

add(topic="Electricity and magnetism", diff="HARD", dec=1, noise=0.03, ab=False,
 intro="A robotics team tests how the magnetic field of a bar magnet changes with distance. They use a Hall probe that measures magnetic field strength and place the probe on the axis of the magnet at several distances from its end. Each measurement is made three times and the magnet is not moved.",
 ivn="Distance from magnet", ivu="cm", xs=[2,3,4,5,6], dvn="Magnetic field strength", dvu="mT",
 f=lambda x: 480/x**3,
 iv="distance of the Hall probe from the end of the magnet, from 2 to 6 cm in 1 cm steps", dv="magnetic field strength read by the Hall probe",
 c1="the magnet and its orientation, fixed in a clamp so it cannot move", c2="the direction of the probe and keep other magnetic materials (steel, phones) away", eq="bar magnet, Hall probe and meter, metre rule, clamp stand, wooden bench",
 steps="Clamp the magnet horizontally, place the probe 2 cm from the end along the axis, record the reading, repeat three times, then move the probe back 1 cm and repeat up to 6 cm.",
 proc=dict(r=2, kind="cube"),
 shape="the field strength falls very quickly with distance; it falls to about a third of its value between 2 cm and 3 cm",
 valid=("The probe sensor is inside its case so the true distance is uncertain, and nearby steel or mobile phones disturb the field","the error in the distance is most significant at short distances, where the field changes rapidly"),
 concl=("The magnetic field strength decreases rapidly with distance, roughly in inverse proportion to the cube of the distance","the field of the magnet spreads out in three dimensions, so it gets weaker much faster than the field of a long straight wire"),
 weak="the true position of the sensor inside the probe and magnetic materials nearby", fix="measure from the sensor's marked position, use a non-magnetic bench and ruler, and measure the Earth's field to subtract", why="this makes the distance and field readings accurate",
 impl=("Magnetic fields weaken quickly with distance","so magnetic devices like MRI scanners and hard drives need safety zones, which protect people with pacemakers and data on storage."))

add(topic="Waves, light and sound", diff="MEDIUM", dec=1, noise=0.4, ab=False, absn=True,
 intro="Residents near a busy road want quieter bedrooms. Zoe places a speaker playing a steady tone inside a box and covers the opening with different numbers of layers of acoustic foam. She measures the sound level outside the box with a sound-level meter at a fixed point. With no foam, the level was 82.0 dB. Each test is repeated three times.",
 ivn="Number of layers of foam", ivu="", xs=[1,2,3,4,5], dvn="Sound level", dvu="dB",
 f=lambda x: 82-3.1*x,
 iv="number of layers of acoustic foam, from 1 to 5", dv="sound level measured outside the box",
 c1="the loudness and frequency of the tone from the speaker", c2="the position of the sound-level meter (distance and direction from the box) and the background noise level", eq="speaker in a box, acoustic foam, sound-level meter (or phone app), metre rule, tone generator",
 steps="Play a 500 Hz tone at a fixed volume, cover the box with 1 layer of foam, measure the sound level at a fixed distance, repeat three times, then add a layer each time up to 5 layers.",
 proc=dict(r=2, kind="reduction", base=82.0),
 shape="the sound level decreases steadily, by about 3 dB for each extra layer of foam, so the relationship is linear",
 valid=("Background noise from outside the room and reflections from nearby walls affect the readings, and the phone microphone may not be well calibrated","so the readings may not show the effect of the foam alone, and the accuracy is uncertain"),
 concl=("More layers of foam reduce the sound level, with each layer reducing it by about 3 dB","the foam absorbs sound energy and converts it to thermal energy, so less sound energy passes through to the outside"),
 weak="background noise and reflections in the room", fix="carry out the test in a quiet room or an anechoic space and use a calibrated sound-level meter", why="this reduces unwanted noise and improves accuracy",
 impl=("Noise can damage health and concentration","so using sound insulation in schools, homes and roads reduces stress and hearing damage, but the materials cost money and may not be recyclable."))

add(topic="Energy and work", diff="EASY", dec=2, noise=0.04, ab=False,
 intro="A village wants to know how much electricity a small wind turbine will produce. Bayo places a model turbine in front of a fan with different speed settings, measures the air speed with an anemometer and records the potential difference across a 10 Ω load resistor. He takes three readings at each speed.",
 ivn="Wind speed", ivu="m/s", xs=[2,4,6,8,10], dvn="Potential difference", dvu="V",
 f=lambda x: 0.28*x,
 iv="wind speed in the wind tunnel or from the fan, from 2 to 10 m/s in 2 m/s steps", dv="potential difference across the 10 Ω load",
 c1="the turbine (same blades, angle and size) and its distance from the fan (50 cm)", c2="the load resistor (10 Ω) and the direction of the wind, straight at the blades", eq="model wind turbine, variable-speed fan, anemometer, 10 Ω resistor, voltmeter, ruler",
 steps="Place the turbine 50 cm from the fan, set the fan to give 2 m/s measured by an anemometer, record the voltage after 10 s, repeat three times, and increase the speed by 2 m/s each time.",
 proc=dict(r=2, kind="vpower", R=10),
 shape="the potential difference increases by about the same amount for each 2 m/s increase in wind speed, so it is directly proportional to the wind speed",
 valid=("The wind from the fan is not uniform and the voltmeter reading fluctuates, so the turbine does not always receive the speed read from the anemometer","this introduces scatter and might make the trend look less clear"),
 concl=("The potential difference is directly proportional to the wind speed, so the electrical power (V² ÷ R) increases more rapidly with speed","faster wind transfers more kinetic energy to the blades each second so the generator turns faster and induces a larger p.d."),
 weak="the wind speed and the voltage fluctuate", fix="measure the wind speed at the turbine position with a digital anemometer and use a data logger to find the mean voltage over 30 seconds", why="this reduces the scatter and gives a representative reading",
 impl=("Wind power does not release carbon dioxide while generating electricity","so wind farms can reduce emissions that cause climate change, but they affect birds and neighbours, so the sites must be chosen carefully."))

assert len(I) == 32, len(I)

# ---------------------------------------------------------------- builder
def make_data(i, it):
    rnd = random.Random(500 + i)
    xs, dec = it["xs"], it["dec"]
    tr = []
    for x in xs:
        y = it["f"](x); row = []
        for _ in range(3):
            if it.get("poisson"):
                v = round(y + rnd.gauss(0, math.sqrt(max(y, 1))))
            elif it.get("dice"):
                v = round(y + rnd.gauss(0, math.sqrt(y * 5 / 36)))
            elif it.get("ints"):
                v = max(1, round(y + rnd.gauss(0, 0.6)))
            elif it["noise"] < 0.1:
                v = round(y * (1 + rnd.gauss(0, it["noise"])), dec)
            else:
                v = round(y + rnd.gauss(0, it["noise"]), dec)
            row.append(v)
        tr.append(row)
    if it.get("dice"):
        tr[0] = [120, 120, 120]
    m = [sum(r) / 3 for r in tr]
    return tr, m

def fmt(v, n):
    return f"{v:.{n}f}"

def sf(v, n=3):
    from math import log10, floor
    if v == 0: return "0"
    d = n - 1 - floor(log10(abs(v)))
    r = round(v, d)
    return f"{r:.{max(d,0)}f}"

def run_proc(it, xs, tr, m, dec):
    p = it["proc"]; k = p["kind"]; r = p["r"]; x = xs[r]; mr = m[r]
    d1 = dec + 1
    vals = " + ".join(fmt(v, dec) for v in tr[r])
    iv = f"{it['ivn'].lower()} = {x:g} {it['ivu']}".strip()
    dvu = it["dvu"]
    mean_line = lambda: f"Mean = ({vals}) ÷ 3 = {fmt(mr, d1)} {dvu} (1)"
    if k == "speed":
        v = p["dist"] / mr
        return (f"Using the mean of the three results for {iv}, calculate {p['qty'] if 'qty' in p else 'the average speed'} over {p['dist']:.2f} m. Use speed = distance ÷ time.", [mean_line(), f"speed = distance ÷ time = {p['dist']:.2f} ÷ {fmt(mr, d1)} (1)", f"{sf(v)} {p['sunit']} (accept ECF from the mean; 2 to 3 s.f.) (1)"], f"{sf(v)} {p['sunit']}")
    if k == "period":
        T = mr / p["n"]
        return (f"Calculate the period (time for one swing) for a pendulum length of {x} cm, using the mean of the three results.", [mean_line(), f"Divides the mean time for 10 swings by 10: {fmt(mr, d1)} ÷ 10 (1)", f"T = {sf(T)} s (1)"], f"{sf(T)} s")
    if k == "weight":
        F = x * g
        return (f"The student calculates the force pulling on the spring (the weight of the mass). Calculate the force for a mass of {x:.2f} kg, using F = mg and g = 9.8 N/kg.", [f"F = mg = {x:.2f} × 9.8 (1)", f"{sf(F)} N (1)"], f"{sf(F)} N")
    if k == "mu":
        N = x * g; mu = mr / N
        return (f"The coefficient of friction is μ = F ÷ N, where N = mg is the force pressing the block on the table (g = 9.8 N/kg). Use the mean pulling force for {x:.2f} kg to calculate μ.", [mean_line(), f"N = mg = {x:.2f} × 9.8 = {fmt(N, 2)} N (1)", f"μ = {fmt(mr, d1)} ÷ {fmt(N, 2)} = {sf(mu, 2)} (no unit) (1)"], f"{sf(mu, 2)}")
    if k == "fall":
        fall = p["start"] - mr
        return (f"The water started at {p['start']} °C. Calculate the mean fall in temperature after 10 minutes with {x} layers of felt.", [mean_line(), f"Fall = {p['start']} − {fmt(mr, d1)} (1)", f"{sf(fall, 3)} °C (1)"][:2] + [], f"{sf(fall, 3)} °C")
    if k == "isq":
        v = mr * x * x
        return (f"For the distance of {x} cm, calculate the mean light intensity and then the value of intensity × (distance)² in lux cm².", [mean_line(), f"I × d² = {fmt(mr, d1)} × {x}² (1)", f"{sf(v, 3)} lux cm² (accept 2-3 s.f.) (1)"], f"{sf(v, 3)} lux cm²")
    if k == "res":
        R = p["v"] / mr
        return (f"The p.d. across the wire was {p['v']:.2f} V. Use the mean current for a wire length of {x:.2f} m and R = V ÷ I to calculate its resistance.", [mean_line(), f"R = V ÷ I = {p['v']:.2f} ÷ {fmt(mr, d1)} (1)", f"R = {sf(R)} Ω (1)"], f"{sf(R)} Ω")
    if k == "res2":
        R = x / mr
        return (f"Calculate the resistance of the lamp at {x:.1f} V using the mean current and R = V ÷ I, and state what happens to the resistance as the p.d. increases.", [mean_line(), f"R = {x:.1f} ÷ {fmt(mr, d1)} = {sf(R, 3)} Ω (1)", "The resistance increases as the p.d. (and so the filament temperature) increases (1)"], f"{sf(R, 3)} Ω; the resistance increases with p.d.")
    if k == "power":
        P = p["v"] * mr / 1000
        return (f"The solar cell supplies {p['v']:.2f} V. Calculate the mean power output at a tilt of {x}°, using P = V × I. Give your answer in watts.", [mean_line(), f"Converts mA to A: {fmt(mr, d1)} mA = {fmt(mr/1000, 4)} A (1)", f"P = {p['v']:.2f} × {fmt(mr/1000, 4)} = {sf(P)} W (1)"], f"{sf(P)} W")
    if k == "wavespeed":
        v = 2 * mr * p["L"]
        return (f"For a string length of {x:.2f} m, the wave speed on the string is v = 2fL. Use the mean frequency to calculate v.", [mean_line(), f"v = 2 × {fmt(mr, d1)} × {x:.2f} (1)", f"v = {sf(v, 3)} m/s (1)"], f"{sf(v, 3)} m/s")
    if k == "index":
        n = math.sin(math.radians(x)) / math.sin(math.radians(mr))
        return (f"The refractive index of the glass is n = sin i ÷ sin r. Use the mean angle of refraction for i = {x}° to calculate n.", [mean_line(), f"n = sin {x}° ÷ sin {fmt(mr, d1)}° (1)", f"n = {sf(n, 3)} (no unit; accept 2 to 3 s.f.) (1)"], f"{sf(n, 3)}")
    if k == "focal":
        f_ = x * mr / (x + mr)
        return (f"Use the mean image distance for an object distance of {x} cm and the lens equation 1/f = 1/u + 1/v to calculate the focal length of the lens.", [mean_line(), f"1/f = 1/{x} + 1/{fmt(mr, d1)} (1)", f"f = {sf(f_, 3)} cm (1)"], f"{sf(f_, 3)} cm")
    if k == "shc":
        E = p["P"] * x * 60
        c = E / (p["m"] * mr)
        return (f"Using the mean result for {x} minutes, calculate the specific heat capacity of water, c = E ÷ (m × ΔT), where E = power × time. The mass is {p['m']:.3f} kg and the heater power is {p['P']} W.", [f"Energy E = P × t = {p['P']} × {x*60} = {E:.0f} J (1)", f"Mean ΔT = ({vals}) ÷ 3 = {fmt(mr, d1)} °C (1)", f"c = {E:.0f} ÷ ({p['m']:.3f} × {fmt(mr, d1)}) = {sf(c, 3)} J/kg °C (accept 2 to 3 s.f.) (1)"], f"{sf(c, 3)} J/kg °C")
    if k == "pct":
        pc = mr / x * 100
        return (f"Calculate, using the mean rebound height, the rebound height as a percentage of the drop height for a drop of {x} cm.", [mean_line(), f"(rebound ÷ drop) × 100 = {fmt(mr, d1)} ÷ {x} × 100 (1)", f"{sf(pc, 2)}% (1)"], f"{sf(pc, 2)}%")
    if k == "ke":
        ke = 0.5 * p["m"] * mr ** 2
        return (f"Use the mean speed for a release height of {x} cm and KE = ½mv² to calculate the kinetic energy of the {p['m']:.2f} kg trolley at the bottom.", [mean_line(), f"KE = ½ × {p['m']:.2f} × {fmt(mr, d1)}² (1)", f"KE = {sf(ke, 3)} J (1)"], f"{sf(ke, 3)} J")
    if k == "force":
        t = mr / 1000; F = p["m"] * p["v"] / t
        return (f"The car (mass {p['m']:.3f} kg) is travelling at {p['v']:.1f} m/s and is brought to rest by the foam. Use the mean contact time for {x} mm of foam and F = (m × v) ÷ t to calculate the average force on the car.", [mean_line(), f"F = ({p['m']:.3f} × {p['v']:.1f}) ÷ {fmt(t, 4)} s (1)", f"F = {sf(F, 3)} N (1)"], f"{sf(F, 3)} N")
    if k == "uspower":
        P = x * g * p["h"] / mr
        return (f"Calculate the useful power of the motor when lifting the {x:.2f} kg load, using the mean time and P = (m × g × h) ÷ t with g = 9.8 N/kg.", [mean_line(), f"P = ({x:.2f} × 9.8 × {p['h']:.2f}) ÷ {fmt(mr, d1)} (1)", f"P = {sf(P, 2)} W (1)"], f"{sf(P, 2)} W")
    if k == "meanonly":
        return (f"Calculate the mean number of paper clips lifted with {x} turns.", [f"Adds the three counts: {vals} = {sum(tr[r])} (1)", f"Divides by 3: {fmt(mr, 1)} clips (1)"], f"{fmt(mr, 1)} clips")
    if k == "ratio":
        ra = mr / p["Vp"]; ir = x / p["Np"]
        return (f"For {x} secondary turns, calculate the ratio Vs ÷ Vp using the mean secondary p.d., and compare it with the turns ratio Ns ÷ Np.", [mean_line(), f"Vs ÷ Vp = {fmt(mr, d1)} ÷ {p['Vp']:.1f} = {sf(ra, 3)}; Ns ÷ Np = {x} ÷ {p['Np']} = {ir:.2f} (1)", f"The p.d. ratio is slightly less than the turns ratio, because of energy and flux losses in a real transformer (1)"], f"Vs/Vp = {sf(ra,3)}; Ns/Np = {ir:.2f}; slightly lower than ideal due to losses")
    if k == "vfall":
        h = x / 100; v = math.sqrt(2 * g * h)
        return (f"The speed of a falling magnet is given by v² = 2gh (g = 9.8 N/kg). Calculate the speed with which the magnet reaches the coil when dropped from {x} cm.", [f"v = √(2 × 9.8 × {h:.2f}) (1)", f"v = {sf(v, 3)} m/s (1)"], f"{sf(v, 3)} m/s")
    if k == "corr":
        c = (mr - p["bg"]) / 60
        return (f"The background count in one minute was {p['bg']}. Use the mean count for {x} mm of lead to calculate the corrected count rate in counts per second.", [mean_line().replace("(1)", "(1)"), f"Subtract the background: {fmt(mr, 1)} − {p['bg']} = {fmt(mr - p['bg'], 1)} counts per minute (1)", f"Divides by 60: {sf(c, 3)} counts per second (1)"], f"{sf(c, 3)} counts/s")
    if k == "pctleft":
        pc = mr / p["n0"] * 100
        return (f"Calculate the mean number of dice left after {x} throws and express it as a percentage of the original {p['n0']} dice.", [mean_line(), f"({fmt(mr, d1)} ÷ {p['n0']}) × 100 (1)", f"{sf(pc, 2)}% (1)"], f"{sf(pc, 2)}%")
    if k == "impactE":
        E = p["m"] * g * x / 100
        return (f"Calculate the mean crater diameter for the drop from {x} cm, and the gravitational potential energy the {p['m']:.3f} kg ball loses (E = mgh, g = 9.8 N/kg).", [mean_line(), f"E = {p['m']:.3f} × 9.8 × {x/100:.2f} (1)", f"E = {sf(E, 2)} J (1)"], f"mean {fmt(mr, d1)} mm; E = {sf(E, 2)} J")
    if k == "perarea":
        A = math.pi * (x / 2) ** 2; q = mr / A
        return (f"For the dish of diameter {x} cm, calculate the surface area of the water (area = πr²) and the mean mass lost per square centimetre.", [f"A = π × ({x/2:g})² = {sf(A, 3)} cm² (1)", mean_line(), f"Mass lost per cm² = {fmt(mr, d1)} ÷ {sf(A, 3)} = {sf(q, 2)} g/cm² (1)"], f"A = {sf(A,3)} cm²; {sf(q,2)} g per cm²")
    if k == "latent":
        E = p["P"] * x * 60; L = E / (mr / 1000)
        return (f"The heater power is {p['P']} W. Use the mean mass melted after {x} minutes to calculate the specific latent heat of fusion L = E ÷ m, where E = power × time. Give L in J/kg.", [f"E = P × t = {p['P']} × {x*60} = {E:.0f} J (1)", f"Mean mass = {fmt(mr, d1)} g = {fmt(mr/1000, 4)} kg (1)", f"L = {E:.0f} ÷ {fmt(mr/1000, 4)} = {sf(L, 3)} J/kg (accept 2-3 s.f.) (1)"], f"{sf(L, 3)} J/kg")
    if k == "pressure":
        A = x * 1e-4; P_ = p["F"] / A
        return (f"The force on the plate was {p['F']} N. Calculate the pressure under the plate of area {x} cm² in pascals (1 cm² = 1.0 × 10⁻⁴ m²), using pressure = force ÷ area.", [f"Area = {x} × 10⁻⁴ = {A:.4f} m² (1)", f"p = {p['F']} ÷ {A:.4f} = {P_:.0f} Pa (1)"], f"{P_:.0f} Pa")
    if k == "moments":
        M1 = p["m1"] * g * x / 100; M2 = p["m2"] * g * mr / 100
        return (f"Calculate the moment of the 0.200 kg mass at {x} cm (g = 9.8 N/kg) and the moment of the 0.100 kg mass at its mean balancing distance, in N m. State whether they are approximately equal.", [f"M₁ = 0.200 × 9.8 × {x/100:.2f} = {sf(M1, 3)} N m (1)", f"M₂ = 0.100 × 9.8 × {mr/100:.3f} = {sf(M2, 3)} N m (1)", "The moments are approximately equal, as required for balance (1)"], f"{sf(M1,3)} N m and {sf(M2,3)} N m; approximately equal")
    if k == "cube":
        v = mr * x ** 3
        return (f"To test for an inverse cube relationship, calculate B × d³ using the mean field strength at {x} cm. Give your answer in mT cm³.", [mean_line(), f"B × d³ = {fmt(mr, d1)} × {x}³ (1)", f"{sf(v, 3)} mT cm³ (1)"], f"{sf(v, 3)} mT cm³")
    if k == "reduction":
        red = p["base"] - mr
        return (f"With no foam the level was {p['base']:.1f} dB. Calculate the mean reduction in sound level with {x} layers of foam and the mean reduction per layer.", [mean_line(), f"Reduction = {p['base']:.1f} − {fmt(mr, d1)} = {fmt(red, d1)} dB (1)", f"Per layer = {fmt(red, d1)} ÷ {x} = {sf(red / x, 2)} dB (1)"], f"{fmt(red, d1)} dB; {sf(red/x,2)} dB per layer")
    if k == "vpower":
        P = mr ** 2 / p["R"]
        return (f"Using the mean potential difference at {x} m/s, calculate the power delivered to the {p['R']} Ω load, using P = V² ÷ R.", [mean_line(), f"P = {fmt(mr, d1)}² ÷ {p['R']} (1)", f"P = {sf(P, 3)} W (1)"], f"{sf(P, 3)} W")
    raise KeyError(k)

def marks_of(ms):
    import re
    t = 0
    for l in ms:
        m = re.search(r"\((\d+)\)\s*$", l)
        t += int(m.group(1)) if m else 1
    return t

def U(u):
    return u if u.startswith('°') or u=='' else ' '+u

def build(part):
    out = []
    for i, it in enumerate(I):
        xs, dec = it["xs"], it["dec"]
        tr, m = make_data(i, it)
        # check trend monotone
        ym = [it["f"](x) for x in xs]
        up = ym[-1] > ym[0]
        assert all((m[j+1] > m[j]) == up for j in range(len(m)-1)), (i, it["ivn"], m)
        ivh = f"{it['ivn']} ({it['ivu']})" if it["ivu"] else it["ivn"]
        dvh = lambda t: f"{it['dvn']}, trial {t} ({it['dvu']})" if it["dvu"] else f"{it['dvn']}, trial {t}"
        rows = [f"{ivh} | {dvh(1)} | {dvh(2)} | {dvh(3)}"]
        for x, r in zip(xs, tr):
            xtxt = (f"{x:.2f}" if any(isinstance(z, float) and abs(z*10-round(z*10)) > 1e-9 for z in xs) else f"{x:.1f}") if isinstance(x, float) else str(x)
            rows.append(f"{xtxt} | " + " | ".join(fmt(v, dec) for v in r))
        ctx = it["intro"] + "\n\nTable: results\n" + "\n".join(rows)
        # (a) design
        ivt, dvt = it["iv"], it["dv"]
        a = part(["Design"], f"Design a method the student could follow to investigate how the {it['ivn'].lower()} affects the {it['dvn'].lower()}. Your method must include: the independent variable and its range, the dependent variable, two control variables and how each is kept constant, the equipment, the steps to follow, and enough data to reach a reliable conclusion.", 6,
            [f"Independent variable and a range of at least 5 values: {ivt} (1)", f"Dependent variable and how it is measured: {dvt} (1)", f"Control variable 1 and how it is kept constant: {it['c1']} (1)", f"Control variable 2 and how it is kept constant: {it['c2']} (1)", f"Suitable equipment listed: {it['eq']} (1)", f"Logical steps in order: {it['steps']} Repeats at least 3 times and the mean is calculated (1)"], "B",
            f"IV: {ivt}. DV: {dvt}. Controls: {it['c1']}; {it['c2']}. Equipment: {it['eq']}. Method: {it['steps']}")
        ptxt, pms, pans = run_proc(it, xs, tr, m, dec)
        pm = marks_of(pms)
        b = part(["Calculate"], ptxt, pm, pms, "C", pans)
        lay = i % 3   # 0: eval3/val2/pat; 1: eval2/val3; 2: val2/eval2/pat1
        pat_m = (2 if pm == 2 else 1) if lay == 0 else (2 if (lay == 1 and pm == 2) else 1) if lay == 1 else 1
        if lay == 2 or (lay == 1 and pm == 3): pat_m = 1
        up_s = "rises" if up else "falls"
        d1 = dec + 1 if dec < 3 else dec
        dline = f"the mean {it['dvn'].lower()} {up_s} from {fmt(m[0], d1)}{U(it['dvu'])} to {fmt(m[-1], d1)}{U(it['dvu'])}".replace("  ", " ")
        patt = f"As the {it['ivn'].lower()} increases from {xs[0]:g} to {xs[-1]:g}{U(it['ivu'])}, {dline}; {it['shape']}".replace("  ", " ")
        if pat_m == 2:
            pms2 = [f"States the direction of the trend using data: {dline} (1)", f"Describes the shape or proportionality of the pattern: {it['shape']} (1)"]
        else:
            pms2 = [f"Describes the trend with data ({dline}) and its shape: {it['shape']} (1)"]
        c = part(["Describe"], f"Describe the pattern shown by the results in the table, referring to the data.", pat_m, pms2, "C", patt)
        # validity
        rel = [(max(r) - min(r)) / (sum(r) / 3) for r in tr]
        hi = max(range(len(tr)), key=lambda j: rel[j]); lo = min(range(len(tr)), key=lambda j: rel[j])
        rel_line = f"Reliability: the repeats agree closely at {xs[lo]:g}{U(it['ivu'])} (range {fmt(max(tr[lo])-min(tr[lo]), dec)} {it['dvu']}) but differ most at {xs[hi]:g}{U(it['ivu'])} ({fmt(min(tr[hi]), dec)} to {fmt(max(tr[hi]), dec)} {it['dvu']}), so " + ("the repeats are generally close and the data reasonably reliable" if rel[hi] < 0.04 else "the reliability is only moderate, with noticeable scatter at some values")
        val_m = 3 if lay == 1 else 2
        if val_m == 3:
            vms = [rel_line + " (1)", f"Validity concern: {it['valid'][0]} (1)", f"Effect on the results or overall judgement: {it['valid'][1]} (1)"]
        else:
            vms = [rel_line + " (1)", f"Validity concern with its effect: {it['valid'][0]}; {it['valid'][1]} (1)"]
        vtext = "Comment on the reliability and validity of the data in the table, referring to the three repeated results." 
        d = part(["Comment"], vtext, val_m, vms, "C", f"{rel_line}. {it['valid'][0]}; {it['valid'][1]}.")
        # conclusion
        cl = it["concl"]
        e = part(["State", "Justify"], "State a conclusion that the data support and explain it using scientific ideas.", 3,
                 [f"Valid conclusion consistent with the pattern: {cl[0]} (1)", f"Supports it with data: {dline} when the {it['ivn'].lower()} goes from {xs[0]:g} to {xs[-1]:g}{U(it['ivu'])} (1)", f"Scientific explanation: {cl[1]} (1)"], "C",
                 f"{cl[0]}. {cl[1][0].upper()+cl[1][1:]}.")
        parts = [a, b, c, d, e]
        ev_m = 3 if lay == 0 else 2
        if ev_m == 3:
            ems = [f"Identifies a specific limitation of the method: {it['weak']} (1)", f"Suggests a realistic improvement: {it['fix']} (1)", f"Explains how it improves the data: {it['why']} (1)"]
        else:
            ems = [f"Identifies a specific limitation of the method: {it['weak']} (1)", f"Suggests a realistic improvement and explains its effect: {it['fix']}, because {it['why']} (1)"]
        f_ = part(["Evaluate", "Suggest"], "Evaluate the method used by the student by identifying one limitation, and suggest one improvement with a reason.", ev_m, ems, "D",
                  f"Limitation: {it['weak']}. Improvement: {it['fix']}, because {it['why']}.")
        g_ = part(["Discuss"], "Discuss one implication of what this investigation shows for society or the environment.", 2,
                  [f"Identifies a valid implication: {it['impl'][0]} (1)", f"Explains or develops it: {it['impl'][1]} (1)"], "D", f"{it['impl'][0]}; {it['impl'][1]}")
        parts += [f_, g_]
        tot = sum(p["marks"] for p in parts)
        assert 17 <= tot <= 20, (i, tot)
        out.append(dict(topic=it["topic"], diff=it["diff"], ctx=ctx, parts=parts))
    return out
