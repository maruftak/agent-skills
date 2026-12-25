---
name: honest-cv
description: Write or tailor a CV where every claim is backed by evidence and the file reads cleanly in applicant tracking systems. Use when someone asks to build, improve or tailor a CV or resume, or says they get no interview calls.
---

# Honest CV

A CV gets someone into a room where they must defend every line. Write only what they can defend.

## 1. Gather evidence before writing

Collect the current CV, public repositories, certificates and the job advert. For each claim note where it comes from. If there is no source, ask. Never invent numbers, job titles, dates, tools or results.

Watch for these:
1. A short project or client engagement presented as a job title.
2. Titles or dates that differ between the CV and the online profile.
3. Features a README describes but the code does not contain. Check the code.
4. Work built with heavy AI help that the person cannot yet explain. Say so and offer practice questions.

## 2. Find out why there are no replies

Ask about right to work, sponsorship, seniority of the roles applied for, and whether rejections arrive at once or never. A better CV cannot fix an eligibility mismatch. Do not guess any of these.

## 3. Write

1. One column, standard headings, no tables, images, icons or text boxes.
2. Order: name and contact, summary, skills, experience, projects, education, achievements.
3. One version per kind of role. Change the headline, summary, skill order and project order.
4. Lead each bullet with what the person did. Add a result only when it is real.
5. The advert's main requirements should be visible in the top half of page one.
6. Two pages at most. Plain words in the person's own variety of English.

## 4. Check

Run the checker on the finished file:

```bash
python3 scripts/check_cv.py "CV.docx" --advert advert.txt
```

It needs only Python. It reports contact details, standard headings, length, stock phrases and advert terms missing from the CV. A missing term is a question for the person, never a reason to add it.

Then read the extracted text once from top to bottom, and open the file to confirm the page count.

## 5. Hand over

List every assumption and every line the person should confirm. State what was not checked.
