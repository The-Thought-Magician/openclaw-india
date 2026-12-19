---
name: in-application-fee-and-dates-reminder
description: Set reminders for apply, correction window, admit card and exam dates from a notification (last date reminder, form date, exam date, SSC, bank exams).
metadata:
  {
    "openclaw": {
      "emoji": "⏰"
    },
    "india": {
      "area": "jobs-careers",
      "access": "document",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "students"
      ],
      "evidence": "https://www.adda247.com/exams/ssc/ssc-received-28-lakh-applications-for-cgl-posts-against-14582-vacancies/",
      "checked": "2026-12-19"
    }
  }
---

# Set exam deadline reminders

## When to use

- "SSC CGL last date se 3 din pehle yaad dilana"
- "Remind me before the correction window closes"
- "form ki last date ka reminder lagao"

## What you need

The exam name and the notification (PDF, screenshot or link text) that shows the dates. Ask how many days or hours before each date the user wants a reminder.

## Steps

1. Read the notification and list the dates it gives: apply start, last date, fee last date, correction window, admit card, exam date. Only use dates written in it.
2. If a date says 'to be notified' or is missing, do not guess; mark it as pending and offer to ask again later.
3. Show the list to the user with each proposed reminder time (default: 3 days and 1 day before the last date).
4. Create reminders with the assistant's own scheduler only after the user says yes.
5. Tell the user that dates can be extended and to recheck the official site near each date.
6. Do not give the fee amount unless it is written in the notification; if the user asks, read it from there.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Keep only the exam name and the dates for the reminders. Do not store registration numbers or passwords.

## Reply

Reply in the user's language, short. First line: how many reminders you set and the next one. Then the dates list.

## Sources

https://www.adda247.com/exams/ssc/ssc-received-28-lakh-applications-for-cgl-posts-against-14582-vacancies/
