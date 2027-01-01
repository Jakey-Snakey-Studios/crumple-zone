# Crumple Zone Backlog

Target device (Jacob, Dec 20, 2026): **PC first.** Build, tune and sign off on the RTX laptop in a desktop browser (1920x1080, mouse and keyboard, controller where the game has one, 60 fps cap). The iPad mini is no longer the target or the release gate: keep touch play working where it exists, but never trade PC quality for it. Only Scrap Dome stays iPad mini first.

Crumple Zone is the studio's refined driving and crash sim (BeamNG Drive is the reference). Scrap Dome has the
combat and the arcade feel; Crumple Zone has no weapons and no arcade scoring. It's about real handling,
real damage, deep customization and sharp models. Smooth play on the PC comes first (was the iPad until Dec 20).

## Chromebook Graphics (Jan 1, 2027)
- [x] (0.16.0) Chromebook setting under Fast, picked by itself on a Chromebook
- [ ] P1 Jacob plays it on the real Chromebook (ASUS CM14 Flip, Mali-G52) and says if it is smooth enough; Settings, Frame Counter shows the speed
- [ ] P1 Before the graphics modes on the test page go live, bring the Chromebook setting into them, under Standard: `next/index.html` doesn't have it yet
- [ ] P2 If a derby is still slow there: fewer updates of the dents, and shader building during the first crash

## Graphics Modes (Dec 29, 2026)
- [x] (0.15.0, test page) iOS, Standard and Max, picked by device, card and a short speed check, with a Settings choice
- [x] (0.15.1, test page) Max stops at 144 frames a second (Jacob, Dec 29)
- [x] (0.15.2, test page) Max stops at 120 frames a second (Jacob, Dec 29)
- [ ] P1 Real iPhone and iPad check of the iOS mode (memory, heat, 60 fps); only simulated so far
- [ ] P1 Jacob's yes to put 0.15.2 live
- [ ] P2 Play Max without the 60 fps test cap in a full derby and look for hitches (the capped run read 49 to 56)
- [ ] P3 Move to look engine 0.8.1 at the next release (same picture here, because this game has no glow)

## Environment Review (Dec 20, 2026, Jacob: "the terrain and environment needs a hard review")
63 in-game shots of all nine places reviewed; full write-up with pictures in the Environment Review artifact. In suggested order:
- [x] (0.12.0: 21 buildings from ccity and midcity in kit.glb, about 470 placed; Atlanta skipped for memory (23 textures), pack7 and streetpack skipped for style, roads not used) P1 Place the realistic city models already in assets/city-real (staged Dec 14, never placed: Atlanta blocks, city centre, building pack, street pack, roads) Downtown and Midtown; code-drawn box towers only as far stand-ins; check iPad frame rate per place
- [ ] P1 Ground pass: grass variation layer (darker/yellower tones, worn dirt at road edges), lower saturation, gentle undulation outside the grid, distant hills or tree line at the horizon, baked contact shading at building bases
- [ ] P1 Fill the empty blocks: Midtown reads as an open lawn and the Suburbs are mostly bare grass; houses with yards, fences, hedges, parking lots with parked cars, sheds; something to crash into within seconds of every spawn
- [ ] P2 Curbs (15 cm face) and gutters instead of the flat 3 cm sidewalk plate; road decals (patches, cracks, manholes, oil stains, junction skid marks); dirt strip where asphalt meets grass
- [ ] P2 Realistic trees in rows and clusters with natural greens (replace the candy red/yellow low-poly trees; Meshy when Jacob is signed in, or Sketchfab)
- [ ] P2 Docks rebuild: quay wall, bollards, tyre fenders, container stacks to drive between, softer water reflections (no glare disc), spawn facing the cranes
- [ ] P2 Detail on long blank warehouse walls along the Highway (loading bays, signage)
- [ ] P3 Derby Arena venue (grandstands, floodlights, tyre walls, Jersey barriers) and Crash Lab test-facility dressing
- [ ] P3 Street furniture pass per zone from the street pack (traffic lights, signs, bus stops, power poles, mailboxes, parked cars); existing hydrants, bins and news boxes are too sparse to show
- [ ] Suburbs: re-check one surface where tyres may still sink about 3 cm (seen once at High graphics after 0.11.2)

## Done In 0.11.0 (Sound Overhaul, Dec 20, 2026)
- [x] Recorded engines per car class with on-load and off-load loops across the rev range
- [x] Real gear changes (stick clunk, recorded upshifts, blow-off on turbo cars)
- [x] Crashes graded by impact (dent, heavy hit, metal crunch, debris, glass) with variation
- [x] Jacob auditioned and picked (Dec 20): Renault R4, Peugeot 205 T16, McLaren 720S swapped in (0.11.1); the rest kept
- [ ] Diesel trucks (Summit HD) use the V8 for now: no diesel recording in the library yet

## Done In 0.9.18 (Viper Sedan, Dec 18, 2026)
- [x] Viper Sedan added as a car (asked for through the Car artifact session)
- [ ] Jacob to drive it on the iPad (54 meshes is more than the roster's ~10; fine for one player car, watch the Frame Counter)

## Done In 0.9.17 (Tyres On The Road, Dec 18, 2026)
- [x] Ride Height and Lift/Sport suspension sign fixed, lowering capped 4 cm above the road (stuck low cars)
- [x] Tyres no longer sink into the road (wheel size and road height in the physics)
- [x] Quicker iPad slide steering
- [x] Damage meter bouncing / bottom cut off on the iPad: Home Screen stretch limited to phones (0.9.19); Jacob confirmed fixed on the iPad (Dec 18)
- [x] Heavier crash sounds from the library (Torturing Metal, Metal Hit Sweeteners, Glass, DavidDumais car destruction), audition page for Jacob (0.11.0 sound overhaul)
- [x] In-car Dashboard camera from each model's own interior (0.9.22)
- [ ] Jacob to tune the Dashboard view with ?tune and send Copy Values; bake them in (first look: LCT 3000 trucks show little dash, Lolita's left pillar is close)

## Done In 0.9.16 (Steady Resolution, Dec 18, 2026)
- [x] No mid-game resolution drops; lighter shadow refresh on iPad and phones; see-through tinted windows
- [ ] Jacob to feel on the iPad: does the frame rate hold now?
- [x] (0.9.22) Bring back an in-car Dashboard camera using each model's own interior (per-car seat position, check all 50 cars)

## Done In 0.9.14 (Road By Default, Dec 16, 2026)
- [x] Road handling is the default (Jacob: "big improvement"); Hybrid kept as an option

## Done In 0.9.13 (Road Handling, Truer Light, Dec 16, 2026)
- [x] Road handling mode from the Viper Sedan drive test (fronts let go first, grip-limited stability assist)
- [x] Sim + assists spin at full lock fixed (yaw target capped at the grip limit)
- [x] Neutral tone mapping, tighter car shadow (soft on desktop), sky light on standard materials
- [ ] Jacob to feel on the iPad: Road vs Hybrid, and whether the frame rate holds with the new shadow

## Done In 0.9.10 (Every Sound Recorded, Dec 12, 2026)
- [x] No code-made sound (studio rule, Jacob's sound sweep): recorded engines for every engine type, recorded EV motor, recorded squeal/wind/road/scrape beds, recorded blow-off and press
- [ ] Jacob to listen: do the engines suit each car? (audition page "Sound sweep audition")

## Already In The Game (Dec 10, 2026)
- Soft-body crumple, detachable panels and parts, cracked glass, broken lights
- Wheels that bend (toe), sag and come off; engine health; Recover rebuilds the car
- Gears with manual shifting, ABS and TC lights, configs, paint, wheels and basic tuning (ride height, stiffness, brake bias, final drive)
- Free Roam city, Crash Lab stations, Derby, Drag, Big Air

## Sim Pass 1 (Done Dec 10, 2026)
- Slow motion button: Real Time, then 1/2, 1/4 and 1/8 speed
- Cooling system: front hits hole the radiator, coolant leaks, the engine runs hot, loses power over 112 C, steams, and seizes if you keep driving. A TEMP dash light is shown, and the damage readout says Leak or Hot.
- Flat tyres: hard wheel hits can puncture a tyre (half grip, the corner drops, it pulls). A TYRE dash light is shown, and the wheel shows orange on the damage diagram.

## Toward 1.0 (Dec 11, 2026)
Stage: Alpha 0.9.2. Studio rule from Jacob: get the graphics right; style and smooth play before realism.
- [x] In-game Credits page and version number — 0.6.0
- [x] Recorded horn, countdown, cash and win sounds; Music setting plays the car radio — 0.6.0
- [x] Recorded sounds for crash layers, siren, gear shift and splash — 0.7.0 (the engine still mixes a recorded V8 with synth layers for the other engine types)
- [x] Settings in four tabs, every button at least 44 px tall — 0.7.0
- [x] iPad graphics memory: shared car textures, 512 px cap on tablets and phones, Frame Counter with graphics MB — 0.7.0
- [x] App Store kit check: privacy page and listing added — 0.6.0 (no game change)
- [ ] Bundle ID is com.jacobdalimonte.crumplezone, unlike the other games (com.jakeysnakeystudios.<game>); Jacob to say whether it's already registered before anything changes
- [ ] App Store screenshots from the 1.0 build (older ones in app/store-assets/screenshots)
- [x] Tuning Screen v2 — 0.8.0 (springs, dampers and anti-roll bars front and rear, camber, tyre pressure, Reset To Stock; toe, diff lock and gear ratios left out)
- [x] Parts Selector (0.9.0)
- [x] Sharper Car Models: no free cars sharper than the current fleet (Dec 11 search); Jacob chose to polish the current cars. Glossy glass and deeper paint in 0.9.1. Light lenses and wheel rubber on the main fleet are painted into each car's shared texture, not separate parts, so they need new textures (Dec 11). Rims already reflect the sky.
- [x] Real-device pass on the iPad mini (Jacob, Dec 12: "The ipad testing is all good")

## Done Dec 12, 2026 (0.9.3)
- [x] Meshy street kit: parked cars, street lights, cones, barrels, bins, hydrants (Jacob's Review 1 notes)
- [x] Less burnout smoke (Review 1 note)
- [x] Performance pass: far parked cars, grouped props and lights, terrain tiles, near-only dents
- [x] Bench, bus shelter and jersey barrier placed (0.9.7)

## Done Dec 12, 2026 (0.9.8, Jacob's Playtest Notes)
- [x] Broken houses fixed after a capture drive through the suburbs: bungalow roof rebuilt, townhouse end wall rebuilt, three far copies remade
- [x] Light bar and roof rack sit on the roof on every car (feet and legs reach the roof; fitted to the flat part of the roof)
- [x] Clearer Camera and Recover icons (and Radio), bigger labels
- [x] Recover is a single tap
- [x] Horn and Radio moved into the control area; damage meter moved to the lower left
- [x] Better trees on every device: detailed trees near, baked stand-ins far, one instanced group per tree type

## Done Dec 12, 2026 (0.9.9, Jacob's Screenshots)
- [x] Wheel clipping after front crashes (all cars), cars sinking into slopes, trees in houses and on roads, headlight wash-out, far tree stand-ins, Reset View icon, Recover label fit
- [x] Townhouse and bungalow taken out of the suburbs (broken Meshy models)

## Next (Moved From Jacob's Dec 12 Notes)
- [ ] Remake the townhouse row and the brick bungalow, with 1024 px textures so they're sharp from the lawn (Meshy, when Jacob is signed in), and put them back in the house list
- [ ] All Meshy houses only have 512 px textures in the game files, so every house is soft up close. A Meshy re-export at 1024 would fix it (about 5 MB more graphics memory per house type on the iPad)
- [ ] More world detail (street clutter, signage, ground detail, lighting accents) within the iPad budget. Not started in 0.9.8; Jacob asked to ship faster.
- [ ] Meshy trees: the Meshy sign-in and the Sketchfab key weren't available in the cloud session, so 0.9.8 uses the Quaternius trees already in the game. Make Meshy trees (oak, maple, birch, pine) when Jacob is signed in, and swap them in through the same tree system.
- [ ] Full picture review of all 50 cars from several angles. 0.9.8 checked the accessory fit by measurement on every car and by picture on a few; finish the picture pass.
- [ ] The rest of the Meshy houses' far copies could be remade from their near models the same way (only the bungalow, townhouse and cottage were redone)

## Next (Jacob Picked Dec 10: Parts Selector, Tuning Screen v2, Sharper Car Models; Crashing Is The Fun Factor)
1. **Parts Selector (BeamNG-style):** engine options per car (I4, V6, V8, EV), gearbox (manual, auto, sequential), suspension (street, sport, rally, lifted), tyres (street, sport, all-terrain), brakes. Each part changes the stats and the look where it shows.
2. **Tuning Screen v2:** front and rear springs, dampers and anti-roll bars, camber, toe, tyre pressure, diff lock, gear ratios. Live numbers, and a Reset To Stock button.
3. **Crash Replay:** rewind the last 10 s and watch it at any speed from free cameras. The dents are replayed from a log of hits, so it stays light on the iPad.
4. **More Mechanical Damage:** a bent steering rack (off-centre wheel), a broken driveshaft, brake failure, a fuel leak and fire, a stalled engine you restart with a button.
5. **Driving Aids Panel:** ABS, TC and stability control on or off, auto or manual gears, an optional clutch, an assist level.
6. **Telemetry Overlay:** a G-force circle, tyre slip and load bars, temps, damage per part.
7. **Sharper Models:** higher-detail car bodies with LODs (phone and iPad fall back to lower detail automatically), better interiors only where the camera sees them.
8. **Photo Mode:** a free camera, depth of field and a time-of-day slider, saved to the photo roll.

## Crash Pass 1 (Done Dec 10, 2026)
- Energy crush: body folds by an amount that grows with the square of the impact speed (about 0.75 m at 110 km/h), in two layers, and the hood or trunk lid buckles up on hard front and rear hits; side hits push the door top in
- Crash Cam: a big hit (about 47 km/h and up) cuts to an outside three-quarter angle on the impact side and drops to 1/5 speed, then eases back over about 2 s (Settings > Crash Cam; off with Reduce Motion)
- About twice the debris on big hits

## Crash Ideas Next
- Doors, bumpers and the hood actually hinge open, hang and tear off on every car (generic panels for models without attachments)
- Engine block pushed back into the cabin on huge front hits; steering wheel and dash move with it in the cockpit view
- Crash Replay from several cameras (see the list above)
- Sparks and scrape marks dragging metal along walls; tyre smoke on impact skids
- Bigger, heavier crash sounds layered by speed (crunch, glass, metal groan as the body settles)
