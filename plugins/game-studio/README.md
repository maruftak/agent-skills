# Game Studio

A skill and nine agents that build professional games of any genre with **all the AIs you have**, not only one. For Claude Code, Codex, Gemini CLI and other tools that read `SKILL.md`.

You say "make me a game". The lead AI looks for the other AIs on your computer, gives each one the job it is best at, and puts the parts together.

| Basic: one prompt, nothing to go on | The target this skill works towards |
|---|---|
| ![A simple low-poly bike racing game in plain daylight](../../docs/game-studio/picture-a-basic.jpg) | ![Concept picture of a wet cliff circuit at dusk with a racing line glowing on the road](../../docs/game-studio/picture-b-target.jpg) |

The left picture is a real frame from code. The right one is AI-made concept art. The skill lists [all 50 differences](skills/game-studio/references/picture-gap.md) and turns each one into a rule for any genre.

## What came out

The first game made with this skill, *False Bend*, running in a browser. This is a real frame:

![A real frame of the finished game: a blue motorbike leaning through a wet left-hand bend at dusk, leaving a glowing amber line](../../docs/game-studio/false-bend-frame.jpg)

- **Story room:** three models pitched, two critics scored without names. The winner: *you lay the glowing line everyone races on tomorrow, so when you flinch at a bend, the whole field flinches there too.*
- **Built by** a lead and three builders at the same time: world, bike, sound. Eight events, four endings.
- **What testing found:** a scripted perfect rider finished everything. The outside tester used a tired, clumsy one, who fell 12 times a lap. After the fix it was 9 falls in the whole season.
- **Honest note:** only Claude was connected that day, so all seats were Claude models. It has not been measured on a real phone yet.

## Install

Claude Code:

```
/plugin marketplace add maruftak/agent-skills
/plugin install game-studio@maruf-agent-skills
```

Codex, Gemini CLI, Cursor and others:

```
npx skills add maruftak/agent-skills --skill game-studio
```

Then say what you want: *"Use game-studio to make a story-based detective game for phones."*

## What happens

1. **Looks for your AIs.** Claude Code, Codex, Gemini, Antigravity, Grok, OpenCode, Ollama and more. Sees who is live in [hcom](https://github.com/aannoo/hcom).
2. **Gives out the jobs.** The default order comes from public tests, with sources and a date. You can hold a bake-off, and the winner is remembered.
3. **Story room.** Three or more AI writers pitch alone, attack each other's stories, rebuild them, and a critic scores without names.
4. **Rules, then look.** One target picture that the whole team works towards.
5. **One minute at final quality,** then the rest.
6. **An outside tester.** Never the AI that built it. Eight gates, each with proof.
7. **Keeps going.** Levels and seasons are data. Plans, decisions and next jobs are written down, so any AI can continue next month.

## The team

| Agent | Job |
|---|---|
| story-writer, story-critic | The story room |
| systems-designer | Rules, rewards, difficulty |
| gameplay-engineer | Controls, physics, opponents, saves |
| graphics-engineer | Light, world, camera, effects |
| asset-artist | Characters, vehicles, props, target picture |
| ui-designer | Screen display, menus, touch |
| sound-designer | Sound and music |
| playtester | Tries to break it |

## The tools inside

```
python3 scripts/crew.py scan                      # which AIs are here
python3 scripts/crew.py assign                    # who does what
python3 scripts/crew.py prompt ROLE --task "..."  # job file, and the command to run it
python3 scripts/new_game.py "Name"                # notes and content folders
python3 scripts/check_game.py game/index.html     # plays it on three screen sizes
python3 scripts/look_gap.py target.png frame.png  # numbers for the visual gap
```

Plain Python. `check_game.py` needs Playwright and `look_gap.py` needs Pillow. The rest needs nothing.

## Honest limits

- It works with one AI too. More AIs give you more disagreement, which is the point.
- The Codex, Gemini and hcom commands were checked against each tool's own `--help` (Codex 0.180.0, Gemini 0.74.1, hcom 0.7.32). Handing a whole build to Codex or Gemini has not been tried yet. Reports welcome.
- Rankings change every week. The script warns you after 60 days.
- A phone browser game will not look like a big console game. The skill says so and spends the effort where it shows.
- Long team runs use a lot of tokens.

It never reads your keys. It keeps other AIs inside the game folder, and asks before it publishes or spends.

MIT licence. If it helped you make something, a star helps others find it.
