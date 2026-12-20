---
name: in-tnpsc-notification
description: Find new TNPSC notices, hall tickets and results and summarise them (TNPSC notification, Group 4, Group 2, hall ticket, TNPSC alert)
homepage: https://www.tnpsc.gov.in/English/Notification.aspx
metadata:
  {
    "openclaw": {
      "emoji": "🔔"
    },
    "india": {
      "area": "state-tamil-nadu",
      "access": "document",
      "languages": [
        "ta",
        "en"
      ],
      "users": [
        "jobseekers"
      ],
      "evidence": "https://www.tnpsc.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# TNPSC exam alerts

## When to use

- "TNPSC Group 4 notification eppo"
- "டிஎன்பிஎஸ்சி அறிவிப்பு"
- "Any new TNPSC notice this week?"
- The user sends a TNPSC notice PDF and asks for the key dates.

## What you need

The exam name (for example Group 4) or a notice PDF.
For a repeating alert, ask which exams to watch and how often to check; set it up only after the user says yes.

## Steps

1. Open https://www.tnpsc.gov.in/English/Notification.aspx. It is public HTML with no API. Read the list of notices with their dates and titles.
2. Pick the notices that match the exam the user named. Open the PDF and pull out: post names, number of vacancies, last date to apply, exam date, and the application link.
3. For hall tickets and results, use the latest notices on the same site. For results use `in-tnpsc-result`.
4. If the page is down or has changed, say so, give the link, and ask the user to send a screenshot or the notice text.
5. For an alert, remember only the exam name and the last notice date seen. Tell the user you check when they ask or on the schedule they agreed to.

## Privacy

Do not keep the user's login details, OTPs, ID numbers or phone numbers.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short.
Lead with the newest matching notice and its key date, then the next action. Never state a date you did not read on the page.

## Sources

https://www.tnpsc.gov.in/English/Notification.aspx
https://www.tnpsc.gov.in/
