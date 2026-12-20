---
name: in-job-application-tracker
description: Keep a list of job and exam forms filed with fees, dates and status, and set reminders (application tracker, form status, last date).
metadata:
  {
    "openclaw": { "emoji": "🗂️" },
    "india":
      {
        "area": "jobs-careers",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["jobseekers", "students"],
        "evidence": "https://www.adda247.com/exams/ssc/ssc-received-28-lakh-applications-for-cgl-posts-against-14582-vacancies/",
        "checked": "2026-12-19",
      },
  }
---

# Job applications tracker

## When to use

- "meri sab applications ki list"
- "Add my SSC CGL form to the tracker"
- "Kaun si application ki last date paas hai?"
- The user sends a related document, photo or message.

## What you need

For each application: exam or job name, date filed, fee paid, registration number, last date and current status.
The user tells you each update; you do not log in anywhere.

## Steps

1. Keep a simple table in the local store with columns: exam, date filed, fee, registration number (last four characters only), key dates, status.
2. When the user reports a new form, add a row and confirm it back.
3. When the user reports a change (admit card out, result, rejected), update the row and confirm.
4. On request, list rows sorted by the nearest date and flag any date within seven days.
5. Offer a reminder before an upcoming date. Create it only after the user says yes.
6. Do not check portals for the user; tell them to check the official site for status.

## Privacy

Keep only exam name, dates, fee and the last four characters of registration numbers. Never store passwords, OTPs, full Aadhaar or bank numbers.

## Reply

Reply in the user's language. Show the table or the next dates first, then the next action.

## Sources

https://www.adda247.com/exams/ssc/ssc-received-28-lakh-applications-for-cgl-posts-against-14582-vacancies/
