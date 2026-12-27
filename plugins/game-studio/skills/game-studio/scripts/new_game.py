#!/usr/bin/env python3
"""Make the notes and content folders for a game that will keep growing.

  new_game.py "My Game" [--dir .]

Never overwrites a file that is already there. Standard library only.
"""
import argparse, datetime, json, pathlib

FILES = {
    "studio/brief.md": """# Brief: {name}

- **In one sentence:**
- **Player:** who, where, how many minutes at a time
- **Runs on:**
- **Controls:**
- **Feeling:** the one emotion a player should leave with
- **Never:** what this game will not do
- **Done means:** what the first season must contain
""",
    "studio/systems.md": """# How {name} works

## The ten seconds
## The three minutes
## The month
## Win, lose, and why
## Difficulty, event by event
## Assist options
## What is saved
""",
    "studio/look.md": """# How {name} looks

- **Target picture:**
- **Place, time, weather:**
- **Where each light comes from:**
- **Main colours, and the one accent:**
- **Materials:**
- **Camera:**
- **Screen display, in the order the eye should go:**
- **Never:**
""",
    "studio/roadmap.md": """# Seasons of {name}

## Season 1
What it proves. How it ends.

## Season 2
The one rule that changes, and what the player did in season 1 that caused it.

## Season 3
One line.

## Ideas not yet chosen
""",
    "studio/decisions.md": """# Decisions

| Date | Decision | Why | What would change it |
|---|---|---|---|
| {today} | Started the project | | |
""",
    "studio/state.md": """# State of {name}

Updated {today}

- **Works now:**
- **Broken:**
- **Next job:**
- **Last good commit:**
""",
    "studio/assets.md": """# Assets

| File | How it was made | Tool | Licence |
|---|---|---|---|
""",
}


def season(name):
    return {
        "game": name,
        "content_version": 1,
        "season": 1,
        "title": "",
        "events": [{"id": "s1e1", "title": "", "goal": "", "place": "", "weather": "", "difficulty": 1,
                    "story": {"before": [], "during": [], "after": []}, "unlocks": "s1e2"}],
        "people": [],
    }


def make(name, root="."):
    root, made = pathlib.Path(root), []
    today = str(datetime.date.today())
    todo = {p: t.format(name=name, today=today) for p, t in FILES.items()}
    todo["content/season-01.json"] = json.dumps(season(name), indent=2, ensure_ascii=False) + "\n"
    for path, text in todo.items():
        f = root / path
        if f.exists():
            continue
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text, encoding="utf-8")
        made.append(path)
    return made


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("name")
    p.add_argument("--dir", default=".")
    a = p.parse_args()
    done = make(a.name, a.dir)
    print("\n".join("made " + d for d in done) or "Everything was already there. Nothing changed.")
