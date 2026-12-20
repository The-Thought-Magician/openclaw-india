---
name: in-trb-teachers
description: Find TRB and TET teacher exam notices and check eligibility from the notice (TN TRB, TET, teacher recruitment, TET exam date)
homepage: https://www.trb.tn.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🧑‍🏫"
    },
    "india": {
      "area": "state-tamil-nadu",
      "access": "document",
      "languages": [
        "ta",
        "en"
      ],
      "users": [
        "graduates"
      ],
      "evidence": "https://www.trb.tn.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# TRB teacher exam notices

## When to use

- "TET exam eppo"
- "TRB teacher vacancy notification dikhao"
- "ஆசிரியர் தகுதித் தேர்வு அறிவிப்பு"
- The user sends a TRB notice and asks if they can apply.

## What you need

The exam name (TET paper 1 or 2, PG assistant and so on) or a notice PDF.
For eligibility: the user's qualification, teacher training degree and date of birth.

## Steps

1. Open https://www.trb.tn.gov.in/ and read the public notices. There is no API.
2. Find the notice for the exam. Pull out: posts, vacancies, last date to apply, exam date, qualification, age limit and the apply link.
3. Compare the user's details with the notice item by item, as met, not met or check.
4. If the notice is unclear, say so and tell the user to check the PDF on the site.
5. If the site is down or has changed, give the link and ask the user to send the notice text.

## Privacy

Do not keep the user's login details, OTPs, ID numbers or phone numbers.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short.
Lead with the newest matching notice and key date, then eligibility, then the next action.

## Sources

https://www.trb.tn.gov.in/
