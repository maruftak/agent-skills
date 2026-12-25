#!/usr/bin/env python3
"""Search public Greenhouse, Lever and Ashby job boards."""
import argparse, concurrent.futures, json, re, sys, urllib.request

URLS = {
    "greenhouse": "https://boards-api.greenhouse.io/v1/boards/{}/jobs",
    "lever": "https://api.lever.co/v0/postings/{}?mode=json",
    "ashby": "https://api.ashbyhq.com/posting-api/job-board/{}",
}


def parse(kind, data):
    """Turn one board response into (title, location, url) rows."""
    if kind == "greenhouse":
        return [(j["title"], j["location"]["name"], j["absolute_url"]) for j in data["jobs"]]
    if kind == "lever":
        return [(j["text"], j.get("categories", {}).get("location", ""), j["hostedUrl"]) for j in data]
    return [(j["title"], j.get("location", ""), j["jobUrl"]) for j in data["jobs"]]


def fetch(board):
    kind, name = board
    if not re.fullmatch(r"[\w.-]+", name):
        return board, None
    req = urllib.request.Request(URLS[kind].format(name), headers={"User-Agent": "job-board-scout"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return board, parse(kind, json.load(r))
    except (OSError, ValueError, KeyError, TypeError):
        return board, None


def matches(row, title, exclude, location):
    t, loc, _ = row
    return bool((not title or re.search(title, t, re.I))
                and not (exclude and re.search(exclude, t, re.I))
                and (not location or re.search(location, loc or "", re.I)))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for kind in URLS:
        ap.add_argument(f"--{kind}", nargs="*", default=[], metavar="BOARD")
    ap.add_argument("--title")
    ap.add_argument("--exclude")
    ap.add_argument("--location")
    a = ap.parse_args()
    boards = [(k, n) for k in URLS for n in getattr(a, k)]
    if not boards:
        ap.error("name at least one board")
    total, hits = 0, []
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        for (kind, name), rows in pool.map(fetch, boards):
            if rows is None:
                print(f"Skipped {kind} board '{name}'", file=sys.stderr)
                continue
            total += len(rows)
            hits += [(name, *r) for r in rows if matches(r, a.title, a.exclude, a.location)]
    print(f"{total} vacancies read, {len(hits)} matched")
    for row in sorted(set(hits)):
        print(" | ".join(str(x) for x in row))


if __name__ == "__main__":
    main()
