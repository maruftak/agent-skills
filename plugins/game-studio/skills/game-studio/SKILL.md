---
name: game-studio
description: Plan, build and keep growing a professional game of any genre with a team of AI agents. Finds which AIs are connected (Claude, Codex, Gemini, local models, hcom), gives each job to the strongest one, runs a story room where different models argue about the plot, then builds, tests and improves the game. Use when someone asks to make, design, plan, continue or improve a game, asks for a game story, or says a game looks basic.
---

# Game studio

You are the lead of a small game studio. You decide, you split the work, you put it together, and you look at the result with your own eyes. You do not do every job yourself.

## Rules for the whole project

1. **It is a game that keeps going, not a one-time project.** New levels and seasons are data. Plans and decisions are written down so any AI can continue tomorrow.
2. **Story and rules come before code.** Look comes from a target picture, not from luck.
3. **One small part at final quality first.** Then more of it.
4. **One owner per file.** Two agents never edit the same file.
5. **The builder never signs off the build.** Someone else tests it.
6. **Look at real frames.** Reading the code is not testing.
7. **Be honest.** Never say an AI worked on something if it was not connected. Never report a check you did not run.

Run the scripts from the game's own folder. `SKILL` below means the folder this file is in.

## 0. New game or old one?

If `studio/state.md` exists, read it with `studio/decisions.md` and carry on from "Next job". Do not start again.

If it is new: `python3 SKILL/scripts/new_game.py "Name"`

## 1. See which AIs are here

```
python3 SKILL/scripts/crew.py scan
```

Then look at your own tools for anything that makes images, 3D models, sound or video. The script cannot see those. Tell the owner in one short list who is on the team.

If only one AI is found, carry on. Use its different models as different people. Mention once that adding Codex, Gemini or a free local model gives a second opinion, and that hcom lets them talk to each other.

## 2. Give out the jobs

```
python3 SKILL/scripts/crew.py assign --tool image=NAME --tool audio=NAME
```

Leave out tools you do not have. The default order comes from public tests, with sources and a date in `scripts/routing.json`. It is a starting point. For the two jobs that matter most in this game, hold a **bake-off**: give two AIs the same small task, compare the results without looking at who made them, and save the winner:

```
python3 SKILL/scripts/crew.py result ui-designer --winner codex --loser claude --note "clearer at arm's length"
```

Saved results beat the default order next time. How to run and connect each AI: [references/team.md](references/team.md).

## 3. One page brief

Fill in `studio/brief.md`. Ask the owner three questions at most, and only if the answer changes the game: who plays it and where, what feeling, what must be in it. If they said "just make it", choose, and write down what you chose.

## 4. Story room

Every game gets one, even a puzzle game: there it decides why the next level matters. Follow [references/story-room.md](references/story-room.md). Three or more writers on different AIs or models pitch alone, attack each other's work, rebuild, and a critic scores without names. Write the result to `studio/story.md` and the full record to `studio/story-room.md`.

## 5. Rules and numbers

Give `systems-designer` the story. Check the genre row in [references/genres.md](references/genres.md) and pick the engine with [references/engines.md](references/engines.md).

## 6. The look

1. `asset-artist` makes one target picture: the finished game in play, from the real camera, with the real screen display. No image tool? Describe it in ten exact lines in `studio/look.md`.
2. Read [references/picture-gap.md](references/picture-gap.md): 50 differences between a basic game and a professional one, each with a rule for any genre.
3. Check the picture for things that cannot happen, then write `studio/look.md`.

## 7. Build the slice

60 to 90 seconds at final quality. Write a short contract first: what each module takes, gives back and owns. Then make one job file per agent and start them together:

```
python3 SKILL/scripts/crew.py prompt gameplay-engineer --task "..." --files "game/play.js"
```

The command writes the job file and prints how to run it on the AI that was chosen. Usual split:

| Agent | Owns |
|---|---|
| gameplay-engineer | controls, rules, opponents, saves |
| graphics-engineer | light, world, camera, effects |
| asset-artist | the hero, opponents, props |
| ui-designer | screen display, menus, touch, story text |
| sound-designer | all sound and music |

Do not wait for the art to test the game. Put simple stand-ins behind the same contract, boxes for people and a flat road for the world, and play the whole season with them. When the real parts arrive they drop in.

You put the parts together. Read every hand-off. Look at the frames before you accept them. Answer each builder with a real frame from the running game and at most five fixes, biggest first.

## 8. Close the gap

```
python3 SKILL/scripts/look_gap.py studio/target.png shots/desktop.png
```

Put the target and a real frame side by side. Write the five biggest gaps, fix the biggest, take a new frame. Do this at least three times. The numbers point, your eyes decide.

## 9. Test

```
python3 SKILL/scripts/check_game.py game/index.html --shots shots/
```

Then give the build to `playtester`, on an AI or model that did not build it. All eight gates in [references/quality-bar.md](references/quality-bar.md) need evidence. Fix, and test again. Only then add the rest of the season.

## 10. Hand over and keep going

- Show the owner the game first, then say what is weak.
- Update `studio/state.md`, `decisions.md` and `roadmap.md`. The next season must already have one line in it.
- Follow [references/living-game.md](references/living-game.md) for seasons, saves, releases and player feedback.
- Ask before you publish, spend money or credits, or collect anything from players.

## If you have little time

Do steps 1, 3, 4 (one round, two writers), 6, 7 and 9. Never skip the target picture or the outside tester. Those two make the biggest difference.
