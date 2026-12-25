#!/usr/bin/env python3
"""Make a page of search links for job roles. The person opens them; nothing is scraped."""
import argparse, html, sys, urllib.parse

SITES = ("job-boards.greenhouse.io", "boards.greenhouse.io", "jobs.lever.co", "jobs.ashbyhq.com",
         "apply.workable.com", "jobs.smartrecruiters.com")
SKIP = '-senior -lead -principal -manager'


def queries(roles, places):
    sites = "(" + " OR ".join(f"site:{s}" for s in SITES) + ")"
    for role in roles:
        for place in places:
            yield f"{role}, {place}", f'{sites} "{role}" "{place}" {SKIP}'


def page(roles, places):
    links = "".join(
        f'<li><a href="https://www.google.com/search?tbs=qdr:w&amp;q={urllib.parse.quote_plus(q)}" rel="noreferrer">{html.escape(label)}</a></li>'
        for label, q in queries(roles, places))
    return f"<!doctype html><meta charset='utf-8'><title>Job searches</title><h1>Jobs from the past week</h1><ul>{links}</ul>"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--role", nargs="+", required=True)
    ap.add_argument("--place", nargs="+", default=["London"])
    a = ap.parse_args()
    sys.stdout.write(page(a.role, a.place))


if __name__ == "__main__":
    main()
