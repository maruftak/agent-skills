# A game that keeps going

Do not build a one-time project. Build a small machine that new content can be put into.

## Three layers

| Layer | Holds | Changes |
|---|---|---|
| Engine | Controls, physics, drawing, saving, sound | Rarely, and with care |
| Content | Levels, events, riders, enemies, weather, story lines, numbers | Every season, by editing data |
| Plan | What the game is, what players said, what comes next | Every week |

If adding a level means editing engine code, stop and move that thing into content.

## The notes folder

`python3 scripts/new_game.py "Name"` makes it. It is the memory of the project, so any AI can continue on any day.

| File | Question it answers |
|---|---|
| `studio/brief.md` | Who is it for, where does it run, what is it never |
| `studio/story.md` | The chosen story, and how each beat is played |
| `studio/story-room.md` | What was pitched, scored and turned down |
| `studio/systems.md` | The rules and the difficulty curve |
| `studio/look.md` | The target picture, colours, light, materials |
| `studio/roadmap.md` | Seasons, and what is next |
| `studio/decisions.md` | What was decided, when, why, and what would change it |
| `studio/state.md` | What works today, what is broken, the next job |
| `content/season-01.json` | The first season as data |

Update `state.md` and `decisions.md` at the end of every work session. Do it before you say you are done.

## Seasons

Plan three before building the first.

- **Season 1** proves the main idea and ends with a real ending, not a cut-off.
- **Season 2** changes one rule, because of something the player did in season 1. Same engine, new data.
- **Season 3** is one line only. It keeps you from closing a door too early.

Each season adds one new thing to do, one new place or weather, and one new person. Not three new systems.

## Saves

- Put a version number in the save. Never change the meaning of an old field.
- Keep what the player did, not only how far they got. Next season can use it.
- Test an old save against each new version.

## Listening to players

- After each release, ask three questions: where did you stop, what did you tell a friend, what felt unfair?
- Collect only what you need, say what you collect, and ask first. A local log the player can send is enough for a small game.
- Fix the place where most people stop before you add anything new.

## Release list

Version number. Change note in plain words. Old save opens. All eight gates pass. Known problems are written down. Next season's first job is in `state.md`.

## Fair play

No fake timers, no pay to skip pain you created, no loot boxes, no guilt messages. People come back because something new happened.
