# Agent skills

Small, tested skills for AI coding agents. Plain Python, nothing else to install.

| Skill | What it does |
|---|---|
| [honest-cv](skills/honest-cv/SKILL.md) | Writes and tailors a CV where every claim has evidence, then checks the file |
| [job-board-scout](skills/job-board-scout/SKILL.md) | Finds live vacancies on employers' public job boards |

## Install

Claude Code:

```
/plugin marketplace add maruftak/agent-skills
/plugin install career-skills@maruf-agent-skills
```

By hand, or for other agents that read `SKILL.md` files, copy a folder from `skills/` into your agent's skills folder.

## Privacy

Your CV stays on your computer. The scout only requests public vacancy lists.

## Tests

```
python3 -m unittest discover -s tests
```

If a skill helped you, a star helps other people find it.
