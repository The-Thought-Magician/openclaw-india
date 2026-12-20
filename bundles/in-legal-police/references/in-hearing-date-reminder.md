---
name: in-hearing-date-reminder
description: Save a case CNR from eCourts and remind you before each hearing date, with documents to carry (hearing date, CNR, tareekh, My Cases)
homepage: https://services.ecourts.gov.in/ecourtindia_v6/
metadata:
  {
    "openclaw": {
      "emoji": "⏰",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "legal-police",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "elders",
        "litigants",
        "workers"
      ],
      "evidence": "https://www.drishtiias.com/daily-updates/daily-news-analysis/digital-transformation-of-indian-judiciary/print_manually",
      "checked": "2026-12-19"
    }
  }
---

# Hearing date reminders

## When to use

- "Hearing se 2 din pehle yaad dilana"
- "Remind me two days before my next court date"
- "Meri agli tareekh kab hai? CNR number mere paas hai"

## What you need

The 16-character CNR number of the case, or the case type, number, year and court.
How many days before the hearing the user wants a reminder.

## Steps

1. Ask for the CNR. If the user has a court slip or SMS, read the CNR from it.
2. Open https://services.ecourts.gov.in/ecourtindia_v6/ in the OpenClaw browser and use the case status search by CNR. The official app also has 'My Cases' with notifications; mention it as an option.
3. Ask the user to type the captcha, and any OTP if they log in. If the captcha fails twice, ask for a fresh one; do not retry in a loop.
4. Read the next hearing date, the stage of the case and the court room or judge shown.
5. Offer a reminder at the lead time the user chose, and a second one the evening before. Create reminders only after the user says yes, and note that the hearing date can change, so re-check a day before.
6. Offer a short list of documents to carry: the ID, the case papers, the last order copy, and the lawyer's contact. Do not add items the user did not mention as facts about their case.
7. If the site is down or its layout has changed, say so, keep the last known date and ask the user to confirm it with their lawyer or the court notice board.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Keep only the CNR and next date, and only if the user agrees to reminders. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language. First line: next hearing date and court. Then the reminder you will set and the documents to carry.

## Sources

https://services.ecourts.gov.in/ecourtindia_v6/
https://www.drishtiias.com/daily-updates/daily-news-analysis/digital-transformation-of-indian-judiciary/print_manually
