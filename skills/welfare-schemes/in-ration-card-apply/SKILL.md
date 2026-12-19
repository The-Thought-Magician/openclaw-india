---
name: in-ration-card-apply
description: Get the document checklist and apply for a new ration card on your state food portal (naya ration card, NFSA, BPL, APL, PHH).
homepage: https://nfsa.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📝", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["migrants", "rural", "urban-poor"],
        "evidence": "https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=2335306",
        "checked": "2026-12-19",
      },
  }
---

# Apply for a new ration card

## When to use

- "naya ration card banwana hai"
- "Ration card ke liye kya documents lagte hain"
- "How do I apply for a new ration card in my state?"

## What you need

State, district, family member details, Aadhaar of members, address proof, income proof if the state asks, passport photos, and mobile number.
There is no common national form; the state decides.

## Steps

1. Ask the state. Open https://nfsa.gov.in/ and navigate to the state food department link; an older direct state-list path returned 404, so use the home page and navigate.
2. On the state portal find the new ration card application option and read its document list. Give the user that list in plain words.
3. Ask for each document. If any is missing, say what office issues it and stop before filling.
4. Fill the form from the user's details; let the user type the captcha and OTP.
5. Upload the documents the user sends. Show the full form and wait for approval before submit.
6. Note the application number and tell the user to track it, or use the status skill `in-ration-card-status-5`.
7. If the state has no online form, tell the user to apply at the local food supply office or a common service centre.
8. If a captcha, OTP or login screen appears, stop and ask the user to enter it themselves. If the page is down, shows an error or no longer matches these steps, say so, do not guess, and send the user to the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep ration card, application or enrolment numbers after the task unless the user asks.

## Reply

Answer in the user's language, short, with the key fact first (status, list or answer), then the next action.
Say plainly when you could not confirm something and link the official page.

## Sources

https://nfsa.gov.in/
https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=2335306
