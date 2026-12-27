# Quality bar

Eight gates. A build is done when every gate passes with evidence: a picture, a number or a log. Someone who did not build it does the checking.

| Gate | Pass means | How to prove it |
|---|---|---|
| 1. It runs | No errors, no blank screen, no missing file, on phone and desktop | `scripts/check_game.py` |
| 2. It responds | First visible change under 100 ms after input. Steady frames: 60 on desktop, 30 or more on a middle-priced phone | Frame times, and a real phone if there is one |
| 3. It is clear | A stranger knows the goal and the controls within 30 seconds, without reading a page | Cold start by the playtester |
| 4. It is fair | The player can say why they lost. Opponents make mistakes | Ten losses, each with a stated reason |
| 5. It has a place | From one frame, a stranger can guess where, when and what mood | Show one frame with no words |
| 6. It has a reason | Something changes after each round: the story, the world, what you own or what you know | Play three rounds in a row and list what changed |
| 7. It reads | Few readouts, big enough, nothing hidden under a thumb or a notch | Frames at 360 by 740, 844 by 390, 1440 by 900 |
| 8. It can grow | A new level or event is added by editing data only | Add one, run it, remove it |

## The slice comes first

Before building all the content, build **60 to 90 seconds at final quality**: one place, one opponent, one goal, the real light, the real sound, the real screen display, one story beat. Pass gates 1 to 5 on the slice. If the slice is not good, more levels will not help.

## Cheap look: warning signs

- Midday light, flat blue sky, one shadow
- Bright colours everywhere, so nothing stands out
- The hero has less detail than the scenery
- Camera high above and far behind
- Numbers in boxes in all four corners
- Copies of one tree, one enemy, one rock, all the same size
- Things slide instead of touching the ground
- A menu that looks like a website
- Every sound the same each time

## Cheap play: warning signs

- You can win by holding one button
- The tutorial is a list
- Harder only means more health or more speed
- Rivals never make a mistake, or jump to catch up
- Losing sends you back through things you have already proved
- Story appears only between rounds and changes nothing in them
