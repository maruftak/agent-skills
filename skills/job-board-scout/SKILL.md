---
name: job-board-scout
description: Find live vacancies directly from employers' public Greenhouse, Lever and Ashby job boards. Use when someone wants current openings by title or location without scraping job sites or logging in.
---

# Job board scout

Reads the public job board APIs that employers publish. No account, no login, no personal data sent.

```bash
python3 scripts/scout.py --greenhouse cloudflare elastic --lever palantir --ashby openai \
  --title "security|soc analyst" --exclude "senior|lead|manager" --location "london|remote"
```

`--title`, `--exclude` and `--location` are regular expressions. Board names are the last part of the employer's careers address. A board that cannot be read is listed as skipped.

## After the search

1. A title match is not a fit. Read each advert before recommending it.
2. Quote what it says about right to work and sponsorship. If it says nothing, say that.
3. Check the advert is still open on the day you report it.
4. Do not submit anything unless the person asks, and never answer a form question they have not confirmed.

## Wider search

To reach employers not on your list, make a page of search links and let the person open them:

```bash
python3 scripts/dorks.py --role "junior penetration tester" "soc analyst" --place London Remote > searches.html
```
