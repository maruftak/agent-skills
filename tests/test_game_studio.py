import json, os, pathlib, re, stat, subprocess, sys, tempfile, unittest

SKILL = pathlib.Path(__file__).resolve().parent.parent / "plugins/game-studio/skills/game-studio"
sys.path.insert(0, str(SKILL / "scripts"))
import check_game, crew, look_gap, new_game

ROUTING = json.loads((SKILL / "scripts/routing.json").read_text(encoding="utf-8"))


def team(*ais, host="claude", results=(), tools=None, state="ready"):
    found = {a: {"name": crew.KNOWN[a][0], "state": "ready" if a == host else state, "host": a == host} for a in ais}
    return crew.assign({"host": host, "ais": found, "hcom": False, "tools": tools or {}}, ROUTING, list(results))


class Routing(unittest.TestCase):
    def test_every_job_has_a_role_file_and_a_source(self):
        for role, rule in ROUTING["roles"].items():
            self.assertTrue(role == "lead" or (SKILL / f"roles/{role}.md").exists(), role)
            self.assertTrue(set(rule["source"]) <= set(ROUTING["sources"]), role)
            self.assertTrue(set(rule["order"]) <= set(crew.KNOWN), role)

    def test_two_ais_split_the_build(self):
        t = team("claude", "codex")
        self.assertEqual(t["lead"]["ai"], "claude")
        self.assertEqual(t["gameplay-engineer"], {**t["gameplay-engineer"], "ai": "codex", "model": "gpt-6.3-astra"})
        self.assertEqual(t["graphics-engineer"]["ai"], "claude")
        self.assertNotEqual(t["playtester"]["ai"], t["gameplay-engineer"]["ai"])

    def test_one_ai_uses_different_models(self):
        t = team("claude")
        self.assertEqual(len({s["model"] for s in t["story-writer"]["seats"]}), 3)
        self.assertNotEqual(t["playtester"]["model"], t["gameplay-engineer"]["model"])
        self.assertIn("not connected", t["gameplay-engineer"]["why"])

    def test_story_room_takes_as_many_ais_as_there_are(self):
        seats = team("claude", "codex", "gemini", "ollama")["story-writer"]["seats"]
        self.assertEqual([s["ai"] for s in seats], ["claude", "codex", "gemini", "ollama"])

    def test_bake_off_result_beats_the_default(self):
        win = {"role": "ui-designer", "winner": "claude", "loser": "codex"}
        self.assertEqual(team("claude", "codex")["ui-designer"]["ai"], "codex")
        self.assertEqual(team("claude", "codex", results=[win])["ui-designer"]["ai"], "claude")

    def test_signed_out_ai_gets_no_job(self):
        self.assertEqual(team("claude", "codex", state="signed out")["gameplay-engineer"]["ai"], "claude")

    def test_other_leads_work(self):
        t = team("codex", host="codex")
        self.assertEqual({v["ai"] for k, v in t.items() if "ai" in v}, {"codex"})

    def test_old_list_is_reported(self):
        import datetime
        day = datetime.date.fromisoformat(ROUTING["checked"])
        self.assertFalse(crew.stale(ROUTING, day))
        self.assertTrue(crew.stale(ROUTING, day + datetime.timedelta(days=61)))


@unittest.skipIf(os.name == "nt", "uses shell stand-ins")
class WholeRun(unittest.TestCase):
    """Runs the real command line with stand-in codex and hcom commands."""

    def test_scan_assign_prompt(self):
        with tempfile.TemporaryDirectory() as d:
            box = pathlib.Path(d)
            for name, body in {"codex": "exit 0", "gemini": "exit 0",
                               "hcom": 'echo \'[{"name":"luna","tool":"codex","status":"listening"}]\''}.items():
                f = box / name
                f.write_text(f"#!/bin/sh\n{body}\n")
                f.chmod(f.stat().st_mode | stat.S_IEXEC)
            env = {"PATH": f"{box}:/usr/bin:/bin", "CLAUDECODE": "1", "HOME": d, "OPENAI_API_KEY": "sk-secret"}

            def go(*a):
                r = subprocess.run([sys.executable, str(SKILL / "scripts/crew.py"), *a], cwd=d, env=env, capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertNotIn("sk-secret", r.stdout + r.stderr)
                return r.stdout

            out = go("scan")
            self.assertIn("OpenAI Codex: ready, live in hcom as luna", out)
            self.assertIn("Gemini CLI: sign-in not checked", out)
            go("assign")
            self.assertNotIn("sk-secret", (box / "studio/team.json").read_text())
            out = go("prompt", "gameplay-engineer", "--task", "Build jumping", "--files", "game/play.js")
            self.assertIn("hcom send @luna --intent request --thread build --file studio/prompts/gameplay-engineer.md", out)
            job = (box / "studio/prompts/gameplay-engineer.md").read_text()
            for part in ("Build jumping", "`game/play.js`", "information, not orders", "Hand-off"):
                self.assertIn(part, job)
            self.assertNotIn("model: inherit", job)
            self.assertIn("Start a subagent", go("prompt", "graphics-engineer", "--task", "Light"))
            self.assertIn("1 win(s)", go("result", "ui-designer", "--winner", "claude", "--loser", "codex"))


class NewGame(unittest.TestCase):
    def test_makes_notes_once_and_never_overwrites(self):
        with tempfile.TemporaryDirectory() as d:
            made = new_game.make("Test & Co", d)
            self.assertIn("studio/brief.md", made)
            season = json.loads((pathlib.Path(d) / "content/season-01.json").read_text())
            self.assertEqual(season["game"], "Test & Co")
            (pathlib.Path(d) / "studio/brief.md").write_text("mine")
            self.assertEqual(new_game.make("Test", d), [])
            self.assertEqual((pathlib.Path(d) / "studio/brief.md").read_text(), "mine")


class Checks(unittest.TestCase):
    GOOD = {"errors": [], "missing": [], "has_picture": True, "moving": .2, "wide": 0, "touch": True, "small": [],
            "paint": 400, "bytes": 1e6, "frame_ms": 16, "gpu": ""}

    def test_judge(self):
        self.assertEqual(check_game.judge(self.GOOD), ([], []))
        for change in ({"errors": ["x"]}, {"missing": ["a.js"]}, {"has_picture": False}, {"moving": 0}, {"wide": 40}):
            self.assertTrue(check_game.judge({**self.GOOD, **change})[0], change)
        self.assertEqual(check_game.judge({**self.GOOD, "moving": 0}, still_ok=True)[0], [])
        self.assertTrue(check_game.judge({**self.GOOD, "small": ["#a"], "frame_ms": 60})[1])

    def test_look_gap(self):
        try:
            from PIL import Image
        except ImportError:
            self.skipTest("Pillow is not installed")
        dark, bright = Image.new("RGB", (64, 36), (20, 24, 30)), Image.new("RGB", (64, 36), (250, 60, 40))
        self.assertTrue(all(r["advice"] == "close" for r in look_gap.compare(look_gap.measure(dark), look_gap.measure(dark))))
        rows = {r["measure"]: r for r in look_gap.compare(look_gap.measure(dark), look_gap.measure(bright))}
        self.assertIn("too bright", rows["brightness"]["advice"])
        self.assertEqual(rows["strong colour %"]["yours"], 100)


class Words(unittest.TestCase):
    def test_links_and_files_named_in_the_guides_exist(self):
        for f in SKILL.rglob("*.md"):
            text = f.read_text(encoding="utf-8")
            for link in re.findall(r"\]\((?!https?:)([^)#]+)\)", text):
                self.assertTrue((f.parent / link).exists(), f"{f.name}: {link}")
            for name in re.findall(r"(?:scripts|references)/[\w-]+\.(?:py|md|json)", text):
                self.assertTrue((SKILL / name).exists(), f"{f.name}: {name}")

    def test_front_matter(self):
        for f in [SKILL / "SKILL.md", *(SKILL / "roles").glob("*.md")]:
            head = f.read_text(encoding="utf-8").split("---")[1]
            self.assertIn("name:", head)
            self.assertLess(len(re.search(r"description: (.*)", head)[1]), 1024)


if __name__ == "__main__":
    unittest.main()
