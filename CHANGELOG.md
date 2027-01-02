# Crumple Zone Changelog

Versions follow MAJOR.MINOR.PATCH. 1.0 comes after Jacob's device sign-off. Earlier work (Dec 9 and 10, 2026) is listed in BACKLOG.md under Already In The Game, Sim Pass 1 and Crash Pass 1; this file starts at 0.6.0.

## 0.16.1 — 2027-01-01 · Low Windows (live, small fix)
Jacob, Jan 1: check the menus of all the games; changes go straight live.
- The pause menu stands in two columns in windows 520 to 800 px high. Quit To Garage and Close Game were cut off at 1280x600.
- Nothing else changed, and the test page is as it was. Checked at 1280x600, 1280x720, 1133x744, 1536x826, 1920x1080 and 844x390. Not checked: on a real iPad, or with the Stations button showing.

## 0.16.0 — 2027-01-01 · Chromebook Graphics (live)
Jacob, Jan 1: "new graphics setting for all apps to be able to run on the chromebook so they can be tested". Approved on card 0101-64e1. Built from the live 0.14.1, so the graphics modes of 0.15 (iOS, Standard, Max) are still on the test page only.
- New graphics setting under Fast: Chromebook. A Chromebook picks it by itself. Settings, Sound And Display, Graphics steps through High, Fast and Chromebook; going in or out of Chromebook needs a restart, with a button for it.
- It draws at 720 lines and goes lower by itself when the game can't keep up. Blob shadows, plain car paint, half the smoke and sparks, one headlight beam, nearer haze and detail, no mirrors.
- Cars, tracks, controls and rules are the same: after the same two seconds of driving every car stands in the same place as in High.
- High and Fast are unchanged: same car positions, and pictures no further apart than two runs of the old version.
- What was slow: the PC look (contact shadows, sharpening, grain) also ran on a Chromebook, because its graphics chip isn't an Intel one. After that the processor: 2,400 still objects placed again for every picture, and every car checking every cone and ramp on the island 120 times a second.
- The setting is its own file, `lib/jss-lite.js`, to copy into the other games. `?gfx=chromebook` shows it on any computer.

| Setting (laptop's built-in graphics, processor slowed 4 times) | Free Roam | Derby |
|---|---|---|
| High | 6 to 9 fps | 6 to 10 fps |
| Fast | 11 fps | 9 fps |
| Chromebook | 23 fps | 12 to 19 fps |

Other work was running on the laptop, so read these against each other. No real Chromebook was used.

## 0.15.2 — 2026-12-29 · Max Stops At 120 (test page only)
Jacob, Dec 29: "Cap at 120". This replaces the 144 cap in 0.15.1.
- 60 and 120 Hz screens draw every refresh, and 240 Hz draws an even 120. A 165 Hz screen averages 120 by skipping about three refreshes in eight.
- Checked with simulated screen rates and one run capped at 60: 55 a second, 5.3 ms a picture in the derby, no errors. Heat at the 120 cap was not measured in this game.

## 0.15.1 — 2026-12-29 · Max Stops At 144 (test page only)
Jacob, Dec 29: "ok cap max at 144 fp". This replaces "remove the speed limit on max" in 0.15.0.
- Max draws up to 144 pictures a second. The picture itself and the game's speed are unchanged.
- 60, 120 and 144 Hz screens draw every refresh. A 240 Hz screen draws an even 120. A 165 Hz screen averages 144, so about one refresh in eight is skipped.
- Standard and iOS run as they did.
- Checked with simulated screen rates in a script, and one run capped at 60: 55 a second, 5.3 ms a picture in the derby, no errors. No real fast screen was used.

## 0.15.0 — 2026-12-29 · Graphics Modes (test page only)
Jacob, Dec 29: "can we make iOS modes for our games so that they can play at the right setting on iOS but at max graphics on web browser using RTX when available?" and "remove the speed limit on max".
- The game picks its own graphics: iOS on phones and tablets, Max on a PC with an RTX card, Standard on other computers. It goes by device, then the card's name, then a short speed check.
- Max: drawn at 1.5 times the screen's sharpness or more, shadows that reach nearly twice as far, full detail nearly twice as far away, sharper ground at a distance, bigger mirrors. Nothing lowers it while you play; if it stays under 45 frames a second it says so once.
- Standard: the same picture as the live game. Sharpness now drops a step when the computer can't keep up, and comes back when it can.
- iOS: the iPhone and iPad settings as they were. No picture change there.
- Settings, Sound And Display: Graphics steps through Auto, Standard and Max, and needs a restart. The old High and Fast switch is now called Detail, and is hidden in Max. Anyone who had picked Fast stays on Standard with Fast.
- Links for testing: `?gfx=max`, `?gfx=standard`, `?gfx=ios` (iPad mini) and `?gfx=ios&dev=phone`. `?look=0` still shows the old picture.

| Mode (derby, on the RTX 4060 laptop) | Drawn at | Drawing time | Graphics memory |
|---|---|---|---|
| Live 0.14.1 | 1920x1080 | 4.5 ms | 415 MB |
| Standard | 1920x1080 | 4.8 ms | 414 MB |
| Max | 2880x1620 | 5.7 ms | 739 MB |
| iOS, iPad mini settings | 1586x1041 | 3.8 ms | 223 MB (budget 250) |
| iOS, iPhone settings | 1022x471 | 2.6 ms | 188 MB (budget 200) |

Runs were capped at 60 frames a second and held 49 to 56 (Max in the derby was the 49). Memory leaves out the screen's own buffer, which is about 50 MB more on an iPad by estimate. The iPhone and iPad rows are their settings on a PC: no real phone or tablet was used.

## 0.14.1 — 2026-12-25 · Studio Look (live)
Jacob, Dec 25: "all live."
Jacob, Dec 24: "I want all of our games to share the same design specs, like an engine".
- High Graphics on a gaming PC now uses the shared studio look: soft contact shadows under and between things, uneven shine and light grime on car parts, a crisper picture and a trace of film grain. Colours stay as they were.
- Low Graphics, phones, tablets and laptops without a graphics card are unchanged. `?look=0` shows the old picture.
- 0.14.0 is kept for the hinged panels work, which is on its own branch.

## 0.13.5 — 2026-12-20 · Jakey Out Of The Car
Jacob, Dec 20: "take him out".
- Jakey is out of the driver's seat for now. Cars drive with their own empty cabins again, and their steering wheels and seats are back in place.
- The clear window glass stays.

## 0.13.4 — 2026-12-20 · Jakey In The Seat
Jacob, Dec 20: "the driver still phases, and he needs to lean back into the seat more ... fix the model to the car".
- Jakey now sits back in the car's own seat, leaning back to match it. The driver's seat is cut out of the cabin and slides forward with him (as a real seat would) until his hands reach the wheel, so he no longer floats in front of the seat.
- His head stays level when he leans back.
- Tested on the same 12 cars and a derby crash run.

## 0.13.3 — 2026-12-20 · Jakey On The Real Wheel
Jacob, Dec 20 (Duntov '57 screenshot): Jakey had his own steering wheel instead of the car's, and sat too far back.
- Jakey now drives with each car's own steering wheel. It is found in the car's cabin, cut out of the dash, and turns as you steer; his extra wheel is gone.
- He sits lined up behind that wheel, slid forward until his arms reach it, so he no longer sits behind the front seat (the Ace put him in the back row).
- Tested on 12 cars: Duntov, Compact, Ace, APX, Maureen, Bokaroo, Tow Truck, Kiri '86, Lolita, Fairlane, Urban and Lightbody. A car with no wheel found keeps his own wheel.

## 0.13.2 — 2026-12-20 · Clear Glass
Jacob, Dec 20: windows should be see-through so you can see Jakey driving.
- Car windows are now clear, lightly tinted glass instead of near-black, so Jakey shows through the windscreen and side windows.
- Smashed glass still cracks, but stays see-through.
## 0.13.1 — 2026-12-20 · Jakey Kid-Sized
Jacob, Dec 20: he looked adult-size and a foot stuck out below the car.
- Jakey is now kid-sized (he was drawn at adult size).
- He sits on the seat: rays find the seat under him, keep his feet and toes inside the car (a foot could poke out below the car) and his head under the roof; in cramped cars he is a touch smaller.

## 0.13.0 — 2026-12-20 · Jakey At The Wheel
Jacob, Dec 20: put Jakey in the driver's seat.
- Jakey (the 3D Jacob character) now drives your car. You can see him through the windscreen and windows in Chase, Hood and Orbit views; he hides in the Dashboard view.
- Your car has its own steering wheel that turns as you steer, and his hands hold it and turn with it (up to about 40°, then the wheel slides under his grip on sharp turns).
- One 1.5 MB model, loaded in the background; AI and traffic cars are unchanged.

## 0.12.0 — 2026-12-20 · Real City Buildings
From the environment review: put the real city models in Downtown and Midtown.
- 21 real buildings now line the streets of Downtown, Midtown and the city edge: brick apartments, a pawn shop, a gun shop, a hospital, a strip of shops, an office tower and fourteen Midcity shops and offices, all with their own textures and shopfronts. About 470 are placed in each city; no two in a row are the same.
- Glass towers still make the Downtown skyline; the street-level lots between them are now real buildings instead of plain boxes.
- Midtown now starts on a built-up street lined with shops (it used to start beside a park).
- The buildings are solid: you crash into them like the old ones.
- One 1 MB file for all 21 (textures 512 px), drawn as shared copies so phones and iPads keep their frame rate.

## 0.11.3 — 2026-12-20 · New Loading Screens
Jacob: update the loading screens with new images of new cars and various gameplay angles.
- 23 new loading pictures taken in the game (was one per place, from Dec 12): three per place for Downtown, Midtown, Suburbs, Highway and the Crash Lab Yard, two for the Crash Lab, Docks, Hill Park and Derby Arena.
- Today's cars (Metro LX, Sigil '07, Goblin V12, Palomino Special '67, MD '84 Armored, Urban '10 Enforcer, Phoenix 455 '71 and more) from new camera angles: low front, side tracking, high chase, aerial, rear three-quarter, and a crash through the cones in the Suburbs.
- Each place picks one of its pictures every time you launch the game, so you see different ones; phones still only load ten pictures.
- Big Air keeps its picture.

## 0.11.2 — 2026-12-20 · Engine Up, Gear Clunk Down, Tyres On Top Of The Road
Jacob: "transmission change sound is too loud, engine is too quiet. road is clipping into the tires of all the cars"
- Engines about twice as loud and less muffled; the gear change clunk, upshift and blow-off are about three times quieter, so they sit under the engine.
- Phones and iPads (Low graphics): the soft shadow under each car was drawn 6 cm up and covered the bottom of every tyre, so the tyres looked sunk into the road. It now lies just on the street.
- Sidewalks are drawn 6 cm up but the tyres only knew about the street at 3 cm, so any car on a sidewalk sank 3 cm. Tyres now ride on top of sidewalks.
- Intersections (4.5 cm) and zebra crossings (5 cm) now sit just above the street, so tyres no longer sink into them.
- Measured in Downtown and Midtown at High and Low graphics while driving, cornering and braking: every tyre within 1 cm of the drawn road (was up to 3 to 4 cm into it).

## 0.11.1 — 2026-12-20 · Hidden Pointer
Mouse pointer hides once a controller or light gun is used; moving the mouse brings it back.

## 0.11.1 — 2026-12-20 · Jacob's Engine Picks
Jacob auditioned every sound and picked his favourites.
- Economy fours now use the Renault R4, turbo fours and rally cars the Peugeot 205 T16 (Group B), exotic V8s the McLaren 720S.
- Kept as they were: Audi Quattro, Corvette Z06, Porsche Carrera GT, and all gear change and crash sounds.
- The audition page now plays its sounds even when opened as a saved copy.

## 0.11.0 — 2026-12-20 · Sound Overhaul
Jacob: "The sounds all need a rework. real crashes, real engines, real gear changes. it needs an overhaul."
- Real engines per car class, all recorded: Audi Q2 for economy fours, Citroen DS3 WRC for turbo fours and rally cars, Audi Quattro for fives and sixes, Corvette Z06 for muscle V8s and trucks, Ferrari 458 for exotic V8s, Porsche Carrera GT for V10s and V12s. EVs keep the Ford Puma Rally1 motor.
- Each engine now has on-throttle and off-throttle recordings at four or five points across the rev range, crossfaded by rpm and by how hard you press. Lifting off sounds like lifting off, not just quieter.
- Real gear changes: the Quattro's gear stick clunks into every gear, and flat-out upshifts add a recorded shift (rally crack, Ferrari bark or the Quattro's onboard shift); turbo cars dump the blow-off valve.
- Crashes graded by how hard you hit: a panel dent, a heavy hit, then a metal crunch built from real car-body recordings, with scrap and debris raining down on the biggest ones. Glass has a real windscreen shatter. Each plays at a slightly different pitch and never the same one twice in a row.
- Phones load only the engine of the car you are driving (about 230 KB), the rest when you switch cars.
- Sound Audition page for picking favourites: https://jakey-snakey-studios.github.io/crumple-zone/audition/

## 0.10.0 — 2026-12-20 · Controller Support
Jacob: "I couldn't get Crumple Zone to work with the controller." The game had no controller code at all; now it plays start to finish on an Xbox or PlayStation pad.
- Driving: RT gas and LT brake are pressure-sensitive (hold LT when stopped to back up), the left stick steers smoothly, A is the E-Brake, B recovers, X honks while held, Y changes camera, LB and RB shift down and up, L3 changes the cabin lights, R3 resets the view.
- D-pad: up siren (on cars that have one), down slow-mo, left radio station, right next song. Start or Back pauses and resumes.
- Every menu works with the pad: the D-pad or left stick moves a glowing highlight between the buttons, A selects, B goes back or closes, left and right change sliders, the right stick scrolls long panels. A hint bar shows A Select and B Back (✕ and ○ on PlayStation pads).
- Touch, keyboard and steering-wheel controls are unchanged; whichever you touched last is in charge.
- How To Play lists the controller buttons.

## 0.9.23 — 2026-12-18 · Brighter Interiors
Jacob: check and brighten up or fix the textures in Blender.
- Every car's interior sheet (dash, seats, door cards, wheel) is brighter. In Blender the dark tones were lifted from about 10% to 23% average brightness; whites, gauges and red trim keep their colour.
- Interior plastics and seats are no longer marked partly metal (they rendered near black with nothing to reflect); real chrome bits stay metal.
- Fixed: APX '70 interior was set to pure black; Shvan '92 Traveller and Lolita '91 interiors were dimmed to half.
- Fixed: Lolita '91, Fairheaven LT '80 and SW '84 and Kiri '86 had a broken shading map on the dash and underbody (it cut the light inside the cabin to about 5%), so their dash showed as solid black. They also get their own brighter interior sheet.
- Viper Sedan's soft-touch dash and carpet are a visible dark grey (were near black).
- Phones and iPads download the updated cars once (car cache v5).

## 0.9.22 — 2026-12-18 · In-Car Dashboard Camera
Jacob: do the cars have interiors, and why can't the camera go inside? Then: let me adjust the view to get the camera to feel a certain way.
- The Dashboard camera is back in the Camera button's cycle (Chase, Far Chase, Hood, Dashboard, Orbit). You sit in the driver's seat and see that car's own dash, steering wheel and windscreen, not the old drawn cockpit.
- Each of the 50 cars has its own measured eye point, taken from the model's roof line, the driver's headrest and the seat cushion. All 50 views were checked in a headless render.
- Camera Tuner: open the game with ?tune on the end of its address. In the Dashboard view a panel appears with Forward, Height, Left / Right (per car), Field Of View and Tilt (all cars), plus Reset Car and Copy Values. Settings stay on that device; Copy Values gives the numbers to bake into the game.
- The speed readout stays on screen in the Dashboard view.
- 0.9.20 and 0.9.21 went out with an unfinished version of this camera (the eye sat inside the dash on most cars); this update replaces it.

## 0.9.21 — 2026-12-18 · Viper Green On Old Saves
- Saves that already had the Viper Sedan kept the old dark green (the colour is stored with the car). They now switch to the brighter green once; any colour you picked yourself is left alone.

## 0.9.20 — 2026-12-18 · Brighter Viper Green
- Viper Green is a brighter racing green (#2e8a50, was #215d38): on the iPad it looked close to black. It is still darker than the game's regular green. Its Garage picture is rebaked to match. Lighting and exposure are unchanged.

## 0.9.19 — 2026-12-18 · iPad Screen Fit
Jacob: the bottom of the screen is cut off on the iPad, and the damage meter bounces around.
- The Home Screen fix from 0.9.12 (stretch the game to the full screen height) now runs on phones only. It was made for the iPhone's black strip, but on the iPad it stretched the game past the visible area, pushing the bottom controls off the screen, and each re-check moved the HUD. The iPad pass Jacob signed off (Dec 12) came before that fix. Checked with a Home Screen launch on an iPad screen whose visible area is 40 px short: the game now ends at the visible bottom (was 40 px below it); the iPhone still fills its screen.

## 0.9.18 — 2026-12-18 · Viper Sedan
- New car: the Viper Sedan from the studio drive test, a modern fastback with a turbo straight-six and rear-wheel drive (1640 kg, 500 Nm, 7000 rpm, top speed 250 km/h). It comes in Viper Green, on its own machined wheels with red calipers, and drives with the Road handling.
- Built like the rest of the roster: body, four wheels, headlights, tail lights and a full interior (seats, dash, wheel, screens) as separate crumple parts. It dents, loses panels and wheels, steams, and repaints in the Garage. Its 292 model pieces are merged by material (54 meshes, 110k triangles), pictures are 512 px WebP stored once in assets/cars/tex, and the file is 1.1 MB.
- Its own picture in the Garage and car list, baked with the other cars.
- Checked in the iPad mini test: sits on the road, 0 to 105 km/h in 6 s, a kerb-and-lamppost crash at 70 km/h took it to 51% with the front crushed and a wheel off. Old saves pick it up without losing their cars.

## 0.9.17 — 2026-12-18 · Tyres On The Road, Ride Height Fixed, Quicker Touch Steering
Jacob: the road clips into the tyres, some cars are so low they don't move, and the iPad touch steering isn't responsive enough.
- Ride Height worked backwards: raising it lowered the car, and the Parts Selector's Lift suspension dropped the car 10 cm (Sport raised it 3 cm). Low cars like the Goblin V12 ended up resting on their bellies and couldn't move. Positive now raises, and lowering stops about 4 cm above the road on every car (measured: Goblin V12 at -8 cm keeps 3.7 cm, at +10 cm sits 15 cm up).
- Tyres sit on the road instead of in it. The physics used the stock wheel size, so bigger Garage wheels sank in by the difference, and every tyre sat 3 cm into the street surface, which is drawn just above the ground. The wheels now use their own drawn size and the road height.
- Slide steering is quicker on the iPad: full lock in about 120 px of thumb travel (was about 180 px on the iPad mini), a sharper response near the middle, and a little more lock at speed for touch steering.
- All 50 cars checked in the iPad mini test: every one drives off at 0 cm and at -8 cm.

## 0.9.16 — 2026-12-18 · Steady Resolution, Lighter iPad Shadows
Jacob: low frame rate on the iPad, the resolution kept changing, and the interiors were missing.
- The picture no longer drops to a lower resolution mid-game when frames run slow. Sharpness is chosen once at launch (it had stayed locked on known iPads and iPhones, but other screens stepped down by 0.25 at a time and never came back).
- iPads and phones redraw the sun's shadow every 2 frames at speed and every 4 when slow or stopped (was every frame and every 2). The shadow follows the car the same way; this is the biggest per-frame cost the 0.9.13 tighter shadow added.
- Car windows are lighter tinted glass (55% in place of 97%), so the seats and dash inside every car show from outside.
- Not in this update: the in-car Dashboard camera. It was retired with the old drawn cockpit; on today's car models its viewpoint sits inside the bodywork, so it needs a per-car seat position before it can come back.

## 0.9.15 — 2026-12-18 · Lighter Scenery Files
- The trees, bushes, rocks and Kenney buildings download about 28% smaller (2.46 MB to 1.78 MB over the wire), so the island is ready sooner on a slow connection. Same models and look: shapes are packed with meshopt (positions and texture coordinates kept at full precision), and their pictures are stored as WebP. Checked by rendering all 48 models before and after: identical sizes, no visible change.

## 0.9.14 — 2026-12-16 · Road Handling By Default
Jacob: "big improvement", make it the driving physics.
- Road is now the default handling. Saves that were on Hybrid (the old default) move to Road once; Sim stays Sim. Hybrid is still in Settings > Drive > Handling.

## 0.9.13 — 2026-12-16 · Road Handling, Truer Light
Jacob drove the Viper Sedan drive test and liked its look and handling better, so its lighting and driving ideas come across.
- New handling mode, Road (Settings > Drive > Handling: Hybrid, Road, Sim). The full tyre model with the fronts letting go a little before the rears, and a stability assist that keeps the turn rate to what the tyres can hold. Measured in a half-lock corner at 70 km/h: Hybrid slides 0-2 degrees, Road 4-6, Sim 6-10. Driving Assists Off turns the stability help off. Hybrid stays the default.
- Fix: in Sim with Driving Assists on, the stability assist aimed for a turn rate far beyond the tyres' grip, so full lock at speed spun the car (85 degree slide). Its target is now capped at the grip limit; the same test slides 6-20 degrees and recovers.
- Neutral colour (Neutral tone mapping at 0.95 in place of ACES Filmic at 1.18): paint and signs keep their real colours instead of washing out.
- Sharper car shadows: the sun's shadow covers 48 m around the car instead of 70 m, so each shadow pixel is about a third smaller. On desktop the edges are also soft (iPad and phones keep the cheaper hard edge).
- The time-of-day sky photo now also lights every standard material, not just the car reflections.
- Graphics memory in the Free Roam test: 178 MB (was 166), under the 250 MB iPad budget. Not yet felt on the iPad.

## 0.9.12 — 2026-12-16 · Home Screen Fix
- Fills the whole iPhone screen when played from the Home Screen. Newer iOS left a black strip along the bottom that could hide bottom buttons; the game now stretches to the full screen height (the fix Storm Talon got on Dec 13, now in every studio game).
- After turning the phone, full-screen layers no longer keep the height from the other way round (which pushed menus and the turn card's message off the screen).
- The Turn Your Phone card clears promptly after you turn the phone, and looks again once the turn settles, so it can't hang around when iOS reports the old screen size for a moment.

## 0.9.11 — 2026-12-15 · Faster Download
Studio asset pipeline: compress and share by default. Every car file carried its own copy of the same paint, glass and light pictures, written out as text.
- The title screen downloads 38 MB instead of 118 MB (measured on the iPad mini 6 profile).
- The 50 car files went from 100 MB to 17 MB, and their 139 unique pictures (8.4 MB) now live once in `assets/cars/tex/` and are shared by every car (tools/split_car_tex.py).
- Looks and graphics memory are unchanged: 148 MB on the title, 135 MB in the Garage and 194 MB in Free Roam, under the 250 MB iPad budget. All 50 cars load with all 544 of their textures.

## 0.9.10 — 2026-12-12 · Every Sound Recorded
Studio rule: recorded or licensed sound only. The engines, the electric motor and the driving sounds were all made in code; now they are recordings (tools/rec_audio.py).
- Engines: four-cylinder cars use a Citroen DS3 WRC, six-cylinder cars an Audi Quattro, V8s the Corvette Z06 from Scrap Dome, and V10s a Porsche Carrera GT. Each has a low and a high recorded loop that crossfade with rpm.
- Electric cars hum with a Ford Puma Rally1 driving on its electric motor, in place of the oscillator whine.
- Tyre squeal, wind, road roll and metal scrape are recordings instead of filtered hiss.
- Turbo cars play a recorded blow-off when you lift. The synthesised turbo whistle and overrun crackle are gone (no clean recording fit).
- The Crash Lab press starts with a recorded machine, and the control tick uses the recorded beep.

## 0.9.9 — 2026-12-12 · Clean Crashes, Solid Ground
- Crushed metal stays out of the wheels. A hard front hit used to push the fender through the tyre (seen on the Hazer Turbo). Every wheel now keeps a clear space over its whole suspension travel, and dented panels stop at its edge. This works on every car (test: 631 body points inside the front wheels after a big hit, 0 now).
- Wheels no longer sink into hillsides. Cars were standing on the smooth hill formula, while the grass you see is drawn from 10 m triangles, so on slopes the two differed. Cars now stand on the drawn ground.
- No trees inside houses or on roads. Any tree, shrub or rock whose trunk and canopy overlap a building, another solid object or a town road is left out.
- The townhouse row and the brick bungalow are out for now. Up close, both Meshy models have sheared or warped walls and smeared textures, and they need remaking rather than patching. The suburbs use the other six house types.
- Houses switch to their low-detail copies farther away behind the title menu on iPads, so no low-detail house shows close up.
- Softer headlights at night: dimmer and with a soft edge, so a near wall no longer turns white inside a hard cone.
- Far trees: the stand-ins use three views on three crossed cards with soft edges, so the treeline reads as trees. The pine with log-like stubs at its base is gone; the cleaner pine is used everywhere.
- The Reset View switch has a reset icon (it had a security-camera icon), and the RECOVER label fits on its switch.

## 0.9.8 — 2026-12-12 · Fixed Houses, Better Trees, Clearer Controls
- Broken houses fixed (found on a drive through the suburbs): the brick bungalow's roof had been flattened into a slab with thin ridge strips sticking up, so it looked torn from the street. It has a real hip roof again. The row of townhouses had a gash down one end wall; that wall is rebuilt. The far copies of the bungalow, townhouses and porch cottage are remade from the repaired models.
- Light bars and roof racks sit on the roof. The light bar stands on two feet that reach the roof at each end, and the rack's legs each go down to the roof under them. Both now fit the flat part of the roof, so on wedge cars like the Hazer Turbo they no longer run back over the sloping rear window.
- Trees: every device gets the detailed trees (iPads and iPhones had the blocky low-poly set). Far trees are cheap two-card stand-ins drawn from the real trees, and each tree type is one group for the whole island.
- Camera and Recover have new icons (a video camera, and a car with a turn-back arrow), and Radio shows a radio instead of a speedometer. Switch labels are bigger.
- Recover works with a single tap. You no longer hold it.
- Horn and Radio moved from the top of the screen into the control area, above Slow-Mo, Camera and Recover.
- The damage meter moved down to the lower left.
- iPad mini (1133x744, 2x), Free Roam start: draw calls 121 to 87, triangles 324k to 238k, texture memory 147 MB to 141 MB. Title screen: 134 to 127 draw calls, 407k to 238k triangles.

## 0.9.7 — 2026-12-12 · Street Furniture And A Full Garage
- Meshy park benches line park and plaza edges (124), bus shelters stand by some parks (11) and concrete jersey barriers flank the road-works lanes (8). They're solid, and draw only near you.
- The garage shows a picture for all 50 vehicles right away. Before, about 18 cards stayed blank until that car's model had loaded.
- The slow-motion switch is labelled Slow-Mo and shows 1/2, 1/4 or 1/8 while it's on. Tapping it no longer wipes the switch's frame.

## 0.9.6 — 2026-12-12 · Readable Controls
- Pedals are colour-coded so each reads at a glance: green Gas, red Brake, amber E-Brake. Their labels are bigger and brighter.
- The labels on the dashboard switches (Horn, Radio, Camera, Recover) went from 8 px to 10.5 px, and they still show on phones in smaller type. The icons are a little bigger.
- The switches fade less when you're not touching them.
- Warnings like "Engine dead · Pause to repair" sit in an amber pill instead of small grey text.
- The gear badge is dark with a red ring instead of a solid red disc.

## 0.9.5 — 2026-12-12 · Real Suburbs
- The suburbs have 8 new Meshy houses: brick bungalow, colonial with garage, porch cottage, duplex, modern, ranch, 70s split-level and a row of townhouses.
- Houses sit squarely on their lots facing the street. The old models were off-centre, so they hung off their bases.
- Distant houses stay houses. Before, every far building became a city-window box, so the suburbs looked like apartment blocks on the horizon. All the far houses in an 80 m square draw together, so draw calls stay under 150.

## 0.9.4 — 2026-12-12 · Damage Hurts
- A damaged engine loses real power now. Before, even a nearly dead engine kept 35% of its power, so a wrecked car still drove almost normally.
- Below 40% health the engine misfires, cutting in and out. A badly hurt car limps along in first gear, and at 0% it dies.
- Heavy hits to the doors, back or roof now hurt the engine a little too, not just hits to the engine bay.

## 0.9.3 — 2026-12-12 · Real Street Props And Parked Cars
- Parked cars are new Meshy models: sedan, SUV, 90s wagon, pickup and hatchback, each painted its own colour. Glass, lights and tyres keep their real look.
- Street lights, traffic cones, construction barrels, trash bins and fire hydrants are new Meshy models. Cones, barrels, bins and hydrants still get knocked flying the same way.
- Far-away parked cars keep their paint. A bug made every far group share one set of colours, so most turned black.
- Less burnout smoke: about a third as many puffs, smaller and gone sooner.
- Lighter on the iPad mini: title screen 815k to 357k triangles, Downtown 575k to 323k, Suburbs 587k to 409k, all under 150 draw calls. Parked cars, lights and props are grouped so only nearby ones are full detail, and ones past 150 m aren't drawn. The island's ground is split into tiles, far cars only take dents once you're within 45 m, and small repeated props no longer cast shadows on iPads and iPhones.

## 0.9.2 — 2026-12-11 · Smoother Go Again
- Go Again no longer stutters for about 0.15 s on the laptop (likely longer on the iPad). The last round's cars are now cleared away a moment after the new round starts, so the game can reuse the shaders it already built for them instead of rebuilding them.

## 0.9.1 — 2026-12-11 · Sharper Car Finish
- Car windows are now glossy dark glass that reflects the sky, in place of the flat, matte black they had. In the cockpit view the windscreen stays clear of reflections so you can see out.
- Cracked windows turn frosted, so a broken screen reads at a glance.
- Paint has a deeper clear coat, with crisper reflections on every car.
- With the Frame Counter on, the counter sits above the speed readout during a drive, so it no longer covers the objective line at the start of a Derby.
- No new textures, so graphics memory is the same as 0.9.0.

## 0.9.0 — 2026-12-11 · Parts Selector
- The Parts screen (Style > Fine-Tune Parts) has two tabs: Parts and Upgrades. Upgrades keeps the levelled engine, tyre, brake, suspension, weight and cage upgrades.
- Parts lets you pick one of each: Engine (Stock, Turbo 4, V6, V8, Electric), Gearbox (Stock, Automatic, Close Manual, Sequential), Suspension (Street, Sport, Rally, Lifted), Tyres (Street, Sport, All-Terrain) and Brakes (Stock, Sport, Race). Each one has a one-line description, and the spec box beside it updates.
- What the parts change: an engine swap changes power, weight, rev range and the engine sound; the gearbox changes shift speed (Sequential also adds a gear, Close Manual shortens the gears); the suspension changes ride height, springs and roll (Lifted is 10 cm higher and rolls over easily); tyres trade grip on tarmac against grip on dirt, grass and sand; brakes stop shorter.
- Tyres in Parts and Tyres in Style are the same setting, so the tyre you see on the car is the one you drive on.
- Graphics memory fixes from the laptop test of 0.8.0 at iPad mini 6 size (Garage 407 MB, Derby up to 514 MB, nothing released on the way back). Car pictures no longer used by anything on screen are now released from the graphics chip, after Garage thumbnails are drawn, when a drive starts, and when you return to the Garage.
- The Garage draws only the car pictures you can see (plus a little ahead as you scroll), one at a time with a short gap, instead of all 50 at once. The 6-second stutter when the Garage opened came from drawing all 50.
- Tuning screen fixed: the cards no longer overlap or run off the bottom. The list now scrolls, and Reset To Stock stays below it.
- Car textures use 4x anisotropic filtering, so badges, grilles and panel lines stay sharp when seen at an angle (no extra graphics memory).

## 0.8.0 — 2026-12-11 · Tuning Screen v2
- The Tuning tab has three groups. Body And Gearing keeps ride height, overall springs, brake bias and gearing. Front And Rear Suspension adds front and rear springs, dampers and anti-roll bars. Wheels And Tyres adds camber and tyre pressure.
- Each setting changes the physics: front and rear springs, dampers and anti-roll bars act on their own axle (and set that axle's ride height), negative camber adds cornering grip but costs some braking and launch grip, lower tyre pressure adds grip and softens the steering response.
- Every slider shows its value as you move it, and Reset To Stock puts all of them back. Changes take effect on your next drive.
- Not in this version: toe, a differential setting and individual gear ratios (the car model has one shared differential and one gear-ratio scale).

## 0.7.0 — 2026-12-11 · iPad Memory, Recorded Crashes And Settings Tabs
- Graphics memory: most cars use the same texture pictures, but every car file carried its own copy, so each car sent them to the graphics chip again (about 40 MB a car, over 1 GB once the Garage had drawn every car). Identical pictures are now shared, and repainted bodies are shared by colour. On iPads and phones, pictures over 512 px are drawn at 512 px (the studio device limit). Every car in the Garage now comes to about 136 MB of car textures on the iPad, down from about 1 GB; a Derby field about 65 MB, down from about 320 MB.
- New Frame Counter (Settings > Sound And Display) shows frames per second and graphics memory; the number turns amber over 200 MB and red over 250 MB.
- Crashes are recorded sounds now: three weights (light, medium, heavy) mixed from recorded metal hits, falling metal and a metal gate slam. The synthesized crunch, thump and ring are gone.
- Siren, water splash and gear shift are recorded sounds (the siren is a recorded tone swept up and down as a wail).
- Settings has four tabs: Driving, Controls, Sound And Display, Driver. Every button is at least 44 px tall, also on phones (they shrank to 34 px before).

## 0.6.0 — 2026-12-11 · Credits, Version And Recorded Sounds
- New Credits page (Settings > Credits) naming every car model maker, the radio music, textures, sky lighting, fonts, icons and sounds. Needed for the App Store, since many of the cars are CC BY.
- The version now shows in Settings and on the Credits page.
- The horn is a real recorded car horn (it was a synthesized buzz). Hold it and it keeps sounding.
- The race countdown, the cash sound, the win sound and the speedo tick are now recorded sounds, and button taps in the garage use the studio's recorded click.
- Music now means the car radio. With Music on, the radio comes on at your last station when a drive starts (Drive Time the first time). The old synthesized backing loop is gone. Turning the radio off from the dash also turns Music off.
- Breaking glass no longer adds a synthesized tinkle on top of the recorded glass.
