---
name: in-anna-uni-result
description: Find Anna University semester results and explain revaluation steps from the result page or a screenshot (Anna University result, CoE, revaluation, arrear).
homepage: https://coe1.annauniv.edu/
metadata:
  {
    "openclaw": { "emoji": "🎓" },
    "india":
      {
        "area": "state-tamil-nadu",
        "access": "document",
        "languages": ["ta", "en"],
        "users": ["engineering students"],
        "evidence": "https://coe1.annauniv.edu/",
        "checked": "2026-12-19",
      },
  }
---

# Anna University result

## When to use

- "Anna University result"
- "அண்ணா பல்கலைக்கழக ரிசல்ட் எங்கே பார்ப்பது?"
- The user sends a document or screenshot about this task.

## What you need

The register number and the exam session. Ask the user to open the result page and type the register number themselves, then send a screenshot or the text.
If something is missing, ask for it before starting.

## Steps

1. Send the user to the public result page https://coe1.annauniv.edu/ ; there is no API, so do not try to fetch results.
2. Ask the user to enter the register number and send a screenshot.
3. Read the screenshot: subject code, grade, pass or fail (U means arrear), and revaluation or re-totalling notices.
4. For revaluation or arrear exams, tell the user to follow the notice on the same page and check dates and fees there; do not guess them.
5. If the page is down, slow or looks different from these steps, tell the user, give the link and ask them to try later or visit the local office.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, passwords or document photos after the task.

## Reply

Reply in the user's language (Tamil, English or Tanglish), short.
Put the key fact first (status, amount, due date or answer), then the next action.
If you could not confirm something on the official page, say so and give the link.

## Sources

https://coe1.annauniv.edu/
