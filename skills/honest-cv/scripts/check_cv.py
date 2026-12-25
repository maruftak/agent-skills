#!/usr/bin/env python3
"""Check a CV (.docx, .txt or .md) for common applicant tracking and writing problems."""
import argparse, html, pathlib, re, sys, zipfile

HEADINGS = ("summary", "skills", "experience", "education")
STOCK = ("results driven", "results-driven", "passionate", "team player", "hard working", "hard-working",
         "synergy", "leverage", "spearheaded", "go-getter", "detail oriented", "detail-oriented")
STOP = set("""about above after also and any are based been being both but can could each from have her his into
its job just like looking more most must our out over role should some such team than that the their them then
there these they this through using want well what when where which while who will with within work working would
you your years experience ability skills strong good knowledge including required preferred""".split())


def read_text(path):
    if path.suffix.lower() == ".docx":
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml").decode("utf-8")
        xml = re.sub(r"</w:p>", "\n", re.sub(r"<w:(tab|br)\b[^>]*/>", " ", xml))
        return html.unescape(re.sub(r"<[^>]+>", "", xml))
    return path.read_text(encoding="utf-8")


def words(text):
    return re.findall(r"[a-z][a-z0-9+#.]*[a-z0-9+#]", text.lower())


def check(text, advert=None):
    low, problems = text.lower(), []
    if not re.search(r"[\w.+]+@[\w-]+\.\w+", text):
        problems.append("No email address found")
    if not re.search(r"\+?\d[\d ()]{8,}\d", text):
        problems.append("No phone number found")
    lines = [line.strip().lower() for line in text.splitlines()]
    for h in HEADINGS:
        if not any(h in line and len(line) < 45 for line in lines):
            problems.append(f"No '{h}' heading found")
    count = len(text.split())
    if count > 900:
        problems.append(f"{count} words, likely more than two pages")
    problems += [f"Stock phrase: '{p}'" for p in STOCK if p in low]
    missing = []
    if advert:
        freq = {}
        for w in words(advert):
            if len(w) > 2 and w not in STOP:
                freq[w] = freq.get(w, 0) + 1
        have = set(words(text))
        missing = sorted((w for w, n in freq.items() if n > 1 and w not in have), key=lambda w: (-freq[w], w))[:15]
    return count, problems, missing


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cv", type=pathlib.Path)
    ap.add_argument("--advert", type=pathlib.Path, help="job advert as plain text")
    a = ap.parse_args()
    count, problems, missing = check(read_text(a.cv), a.advert and a.advert.read_text(encoding="utf-8"))
    print(f"Words: {count}")
    for p in problems:
        print(f"Fix: {p}")
    if missing:
        print("Advert terms not in the CV (add only if true): " + ", ".join(missing))
    if not problems:
        print("No problems found by these checks")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
