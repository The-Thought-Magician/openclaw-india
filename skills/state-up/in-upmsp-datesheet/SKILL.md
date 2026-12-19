---
name: in-upmsp-datesheet
description: Read the UP Board (UPMSP) exam date sheet PDF and give the user's papers, dates and centre or admit card help (board exam kab se, time table, admit card).
homepage: https://upmsp.edu.in/
metadata:
  {
    "openclaw": { "emoji": "📅" },
    "india":
      {
        "area": "state-up",
        "access": "document",
        "languages": ["hi"],
        "users": ["jobseekers", "parents", "students"],
        "evidence": "https://upmsp.edu.in/",
        "checked": "2026-12-19",
      },
  }
---

# Board exam date sheet and centre

## When to use

- "board exam kab se hai"
- "यूपी बोर्ड का टाइम टेबल बताओ"
- "Give me my class 12 UP Board paper dates"

## What you need

The date sheet PDF or a photo of it, the class (10 or 12), and the subjects the student has. For an admit card, the school's admit card or its photo.

## Steps

1. If the user has no PDF, ask them to send it; https://upmsp.edu.in/ returned 403 to the checker and may block automated fetch, so tell the user to download it from there.
2. Read the date sheet. For each of the student's subjects, pull out the date, day, shift and paper code.
3. If an admit card is sent, read the roll number, centre name and address, and the reporting time. Match the subjects against the date sheet and flag a mismatch.
4. Offer reminders for each paper, the day before. Create them only after the user says yes.
5. If the admit card has not come, tell the user to ask the school; admit cards usually go through the school.

## Privacy

Do not keep roll numbers or the student's date of birth after the task unless the user agrees to reminders. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in simple Hindi or the user's language. First line: the first paper, date and shift. Then the other papers in a list.

## Sources

https://upmsp.edu.in/
