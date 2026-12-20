---
name: in-deadline-reminder-2
description: Remind you of ITR due dates, belated, revised and updated return windows and advance tax dates (ITR last date, due date reminder).
homepage: https://www.incometax.gov.in/iec/foportal/
metadata:
  {
    "openclaw": { "emoji": "⏰" },
    "india":
      {
        "area": "income-tax",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["freelancers", "salaried", "shopkeepers"],
        "evidence": "https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions",
        "checked": "2026-12-19",
      },
  }
---

# Tax deadline reminders

## When to use

- "ITR ki last date kab hai?"
- "Remind me before advance tax date"
- "Belated return kab tak bhar sakte hain?"

## What you need

The user's type of filer (salaried, business or freelance, audit case or not), the year, and whether they want reminders. Do not ask for the PAN.

## Steps

1. Do not state any date from memory. Open the due dates calendar on https://www.incometax.gov.in/ (via https://www.incometax.gov.in/iec/foportal/ ) with `web_fetch` and read the dates for the user's filer type.
2. If the page does not load or has changed, give the portal link and ask the user to read the date there; do not guess.
3. List the dates that apply: original ITR due date, belated and revised return limit, updated return window, and the advance tax instalments if the user pays advance tax.
4. Offer a reminder a week before and one day before each date. Create reminders only after the user says yes, and show the dates first.
5. If a date has passed, explain that a later window such as belated or updated return may exist and that the portal shows the fee and conditions.
6. This skill explains what a document says and the official process. For a tax decision, point the user to the linked official page, the official helpline listed there, or a chartered accountant.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Do not keep the user's documents, income figures or login details after the task.

## Reply

Reply in the user's language. First line: the next due date and days left. Then other dates that apply and "Want reminders?".

## Sources

https://www.incometax.gov.in/
https://www.incometax.gov.in/iec/foportal/
https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions
