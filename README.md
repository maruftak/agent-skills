# Agent skills

Small, tested skills for AI coding agents. Plain Python. Two optional game checks need one extra package each.

| Skill | What it does |
|---|---|
| [honest-cv](skills/honest-cv/SKILL.md) | Writes and tailors a CV where every claim has evidence, then checks the file |
| [job-board-scout](skills/job-board-scout/SKILL.md) | Finds live vacancies on employers' public job boards |
| [game-studio](plugins/game-studio/README.md) | A team of AI agents (Claude, Codex, Gemini, local models) that plans, writes, builds and tests professional games of any genre |

## Install

Claude Code:

```
/plugin marketplace add maruftak/agent-skills
/plugin install career-skills@maruf-agent-skills
/plugin install game-studio@maruf-agent-skills
```

Codex, Gemini CLI, Cursor and others:

```
npx skills add maruftak/agent-skills
```

By hand: copy a skill's folder into your agent's skills folder.

## Privacy

Your CV stays on your computer. The scout only requests public vacancy lists. The game studio checks which AI tools you have and never reads a key.

## Tests

```
python3 -m unittest discover -s tests
```

If a skill helped you, a star helps other people find it.
