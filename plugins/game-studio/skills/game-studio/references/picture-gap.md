# The gap between a basic game and a professional one

Two pictures of the same idea, a motorbike race on a coast road.

- **Picture A** is what an AI builds from "make a bike racing game" with nothing else to go on. It is a real frame rendered from code.
- **Picture B** is a target picture of a top-level game. It is AI-generated concept art, not a running game.

Both have a road, a bike, rivals and a screen display. Below is everything that makes one look basic and the other look professional. The last column is the rule to use in **any** genre.

## Measured

| Measure | A | B | What it means |
|---|---|---|---|
| Average brightness (0 to 255) | 137 | 93 | B is lit for a mood, A is lit so you can see everything |
| Very dark pixels | 9% | 39% | B has real shadow, so bright things can shine |
| Very bright pixels | 16% | 3% | In B only important things are bright |
| Strongly coloured pixels | 16% | 1% | In A everything shouts. In B one orange line does |
| Average colour strength | 0.24 | 0.12 | B has half the colour of A |

Measured on both pictures at 960 by 540. `scripts/look_gap.py target.png frame.png` takes the same numbers for your own game.

## 1. Light and mood

| # | A | B | Rule for any game |
|---|---|---|---|
| 1 | Plain midday sun | Dusk, just after rain | Choose a time and a weather with a feeling. Never "default day" |
| 2 | One sun, one fill light | Low sky glow, floodlights, tail lights, sparks | At least three kinds of light: sky, practical lamps, and light made by the action |
| 3 | Lights have no visible source in the world | Lamp posts you can see, with glow in the wet air | Every bright area has a source the player can point at |
| 4 | Flat blue sky | Layered cloud, a gap of pale gold at the horizon | The sky is part of the picture, and gives the light its colour |
| 5 | Shadows are one hard shape each | Soft contact shadow under tyres and knee | Darken where things touch, or they float |
| 6 | Everything equally clear to the horizon | Mist between each row of hills | Fog in layers gives depth and hides what is not built |
| 7 | Same warmth everywhere | Cold scene, warm accents | Pick a cold and a warm side. Give the warm side to what matters |

## 2. Surfaces

| # | A | B | Rule for any game |
|---|---|---|---|
| 8 | One roughness for the whole road | Wet patches, dry patches, puddles, worn rubber | One material needs at least three states |
| 9 | No reflections | Lamps, sky and tail lights stretch down the road | Reflection is the quickest way to look expensive. Fake it if needed |
| 10 | Flat colour on the bike | Paint, matte panels, carbon, rubber, hot metal | Name every material and give each its own shine |
| 11 | Clean kerbs | Scuffed, stained, chipped kerbs with real height | Nothing in the world is new. Add wear where things get touched |
| 12 | Painted lines are perfect | Paint is thin, dirty, and sits on the texture | Decals must take on the surface below them |
| 13 | Grass is a green triangle | Grass has length, mud at the edge, small flowers | The join between two surfaces needs its own material |

## 3. Shapes

| # | A | B | Rule for any game |
|---|---|---|---|
| 14 | Rider made of tubes and balls | A body with weight, folds, seams, armour | The thing nearest the camera gets most of the detail budget |
| 15 | Helmet is a red ball | Shell, visor, vents, pattern | The head tells the player who this is |
| 16 | No hands, levers, screen or chain | Clip-on bars, lever, windscreen, chain, footrest, brake disc | Add the five small parts an owner of the real thing would look for |
| 17 | Tyre is a smooth ring | Wide tyre with tread cuts and a worn edge | Match real proportions before adding detail |
| 18 | Cone trees, all alike | Broken outlines, different heights, gaps | Outline first. Copies must differ in size, turn and gap |
| 19 | Mountains are simple cones | Cliffs with cracks, ledges, plants and rust colour | Large shapes need medium shapes on them, then small ones |
| 20 | Rail is two pipes | Pressed steel barrier, wire fence, concrete block, marshal gap | Set dressing should explain the place |

## 4. Pose and movement

| # | A | B | Rule for any game |
|---|---|---|---|
| 21 | Rider sits on a leaning bike | Rider hangs off, knee down, head to the exit | Pose shows effort and intention. A stiff character kills any engine |
| 22 | Bike leans about 42 degrees | 58 degrees | Push the key pose past real life, then check it still reads |
| 23 | Rivals copy the player's pose | Each rival is at a different point in the corner | Offset every copy in time |
| 24 | Three grey balls for smoke | Fine spray off the tyre, mist behind rivals | Effects are many small things with a direction |
| 25 | Nothing touches the ground | Sparks fly from the knee, in the direction of travel | Every contact makes light, dust, sound or a mark |
| 26 | Slight blur over the whole edge | Ground streaks, bike stays sharp | Blur the world, never the thing being controlled |

## 5. Camera

| # | A | B | Rule for any game |
|---|---|---|---|
| 27 | High and far, looking down | Low, close to the rear wheel | Lower the camera until speed feels slightly uncomfortable |
| 28 | Bike covers part of the road ahead | The road curves away beside the bike | The next three seconds must never be hidden |
| 29 | Fixed distance | Framing that would pull back and widen with speed | Tie camera distance, angle and shake to the main action |
| 30 | Eye wanders: trees, tags, map, bike | Line, bike, rivals, corner, in that order | Decide what is seen first, second and third |

## 6. Screen display

| # | A | B | Rule for any game |
|---|---|---|---|
| 31 | Nine kinds of readout | Six | Remove one. Then remove another |
| 32 | Speed in the far corner | Speed beside the wheel | Put a number where the eye already is |
| 33 | A strip of lights for engine speed | An arc that shows engine speed, limit and gear in one shape | Join related readings into one object |
| 34 | Boost bar on a dark box | No boxes at all | If it needs a box to be read, fix the picture behind it |
| 35 | Lap, time and best lap always on | Only the gap that matters now | Show what changes the next decision. Hide the rest until it does |
| 36 | Name tags over rivals | None. You know them by bike and colour | Make characters readable without a label |
| 37 | Coloured map dots, thick map | Thin white line, small dots | The map is a glance, not a drawing |
| 38 | Racing line is not shown | Painted on the road, white to orange before braking | Put the help inside the world |
| 39 | White, yellow, red, blue, green, orange in the display | White, one orange, one green for "you are gaining" | One text colour, one warning, one good |
| 40 | All numbers heavy and slanted | Three sizes only, one plain narrow typeface | Few sizes, far apart |

## 7. Place and story

| # | A | B | Rule for any game |
|---|---|---|---|
| 41 | Could be anywhere | A cliff circuit above the sea, floodlit, in the north | A stranger should be able to guess where this is |
| 42 | No sign that anyone was here | Tyre marks, worn paint, a lamp left on | Leave proof of life before the player arrived |
| 43 | No question in the picture | Late, wet, third, two bikes ahead: can he do it? | One frame should make someone ask what happens next |
| 44 | Bright toy colours for a race at 214 km/h | Look matches the danger | The art must agree with the stakes |

## 8. What a picture cannot show

A picture is not a game. These decide whether it is good to play, and both pictures are silent about all of them.

| # | Check |
|---|---|
| 45 | Control answers within a tenth of a second |
| 46 | Speed is felt through sound, shake, field of view and wind, not only a number |
| 47 | The player always knows why they lost |
| 48 | Rivals make mistakes and have habits |
| 49 | There is a reason to start the next event |
| 50 | It keeps a steady frame rate on a middle-priced phone |

## Honest limit

A browser game on a phone will not match Picture B pixel for pixel. Most of the gap is not graphics power, though. Rows 1, 3, 4, 6, 7, 9, 21 to 36 and 38 to 44 cost little to run. Spend there first, and leave film-quality skin and cloth to a desktop engine.
