# Choosing how to build it

Pick by where people will play, then by what the owner can keep running.

| Build with | Good for | Think twice when |
|---|---|---|
| Web page, Canvas or Phaser | 2D, quick to share, any phone | Heavy effects or very many objects |
| Web page, Three.js or Babylon.js | 3D that opens from a link | You need film-level graphics |
| Godot | Free, small, 2D and mid-size 3D, phones and desktop | The team already knows another engine |
| Unity | Phones, 3D, many ready-made parts | You want no licence terms to follow |
| Unreal | Top-level 3D on PC and console | Small team, phone first, small download |
| Roblox, Minecraft mods | Young players, friends, ready audience | You want to own the platform |

If nobody says, choose the web page: it opens on the phone in the owner's hand today. Say what it cannot do.

Before you write code, check that the engine is installed (`godot --version`, for example). Read the current documentation for the version you find. Do not rely on memory for function names.

## Limits for a phone web game

- First play under 5 seconds on 4G, and under 10 MB before the first event
- Under 150 draw calls and 300,000 triangles on screen
- One light with shadows. Fake the others
- Limit the pixel ratio to 2, and lower it when frames get slow
- Sound only after a tap. Pause when hidden. Safe areas for notches
- Works with no storage and no network after loading

## Folders

```
game/        engine code
content/     levels, events, lines, numbers (data only)
assets/      pictures, models, sound
studio/      plans, story, decisions, state
tests/       checks that run without a person
```

Use git from the first day. Commit when a gate passes, so there is always a good version to go back to.
