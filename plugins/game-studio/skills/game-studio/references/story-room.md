# Story room

A group of AI agents argues about the story before anyone builds. Different models have different habits, so they catch each other's clichés. One model talking to itself does not.

## Who is in the room

| Seat | How many | Rule |
|---|---|---|
| Writers | 3 to 4 | Each on a different AI if you have them. If you only have one AI, use its different models |
| Critic | 2 if you can | Did not write a pitch. Best on a different AI from the winning writer. Two critics often disagree on first place, and the reason is worth more than the score |
| Lead | 1 | You. You decide, and you write down what you turned down |

`python3 scripts/crew.py assign` fills these seats from what is connected.

## The rounds

Give every seat the same one-page brief: player, platform, session length, genre, mood, and what the game can and cannot build.

**Round 1. Pitch alone.** Writers do not see each other's work. Each returns:

- The game in one sentence a stranger would repeat.
- The player's character: what they want, what they need, what they are wrong about.
- Who or what pushes back, and why that side thinks it is right.
- The choice near the end that has no clean answer.
- Six to eight beats. Every beat names **what the player does with the controls**, not only what they are told.
- The one scene people would tell a friend about.
- What season two is about.

**Round 2. Attack.** Every writer reads all the pitches with the names removed. For each one, including their own:

- The strongest thing to steal.
- The first moment a player would skip.
- The cliché, named plainly.
- The beat that is only talk, with no play in it.

**Round 3. Rebuild.** Each writer returns one new version. They must steal at least one idea from another pitch, and drop their own weakest idea.

**Round 4. Blind score.** The critic scores the new versions from 1 to 5 without knowing who wrote them:

| Test | A 5 looks like this |
|---|---|
| Played, not told | Remove all the text and the feeling still comes through the controls |
| Want against need | The hero must give up one to get the other |
| Fresh | You cannot name another game it copies |
| Buildable | Fits the time, the platform and the team |
| Can grow | Season two needs no reset |
| Clear | A player could retell it after one play |

**Decision.** The lead picks one spine, adds the best stolen scenes, and writes `studio/story.md`. Also write `studio/story-room.md`: every pitch in two lines, the scores, what was turned down and why. Next season starts from that list.

## Rules that keep it honest

- Stop after round 4. More rounds make stories smoother and duller.
- If two pitches come back nearly the same, that idea is the obvious one. Mark it as obvious and ask for a third that cannot use it.
- If the best scene needs the player to do something first, such as make a mistake, build a moment that makes everyone do it. Otherwise many players will never see your best scene.
- Put the emotion in the mechanic. If the hero is losing trust, the controls, the camera, the rival or the clock should show it.
- Write lines people would say out loud. Keep each line on screen under 90 characters.
- No real people, brands, teams or songs. No borrowed characters.
- Record which AI and model held each seat. Never credit an AI that was not connected.

## Running the room

- **Claude subagents:** start all round 1 writers in one go, each with a different `model`. Continue the same agents for rounds 2 and 3 so they remember.
- **hcom:** send round 1 to each agent on its own. Open one thread for round 2: `hcom send @codex-name @gemini-name --intent request --thread story --file studio/room/round-2.md`
- **No hcom:** run each AI's own command with the prompt file. `crew.py prompt story-writer` writes the file and prints the command.
