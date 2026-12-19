---
name: in-ration-card-status-5
description: Track a new ration card or correction application on your state food portal using the reference number (ration card status, rashan card kab banega).
homepage: https://nfsa.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🔎", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi", "bn", "ta"],
        "users": ["rural", "urban-poor"],
        "evidence": "https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=2335306",
        "checked": "2026-12-19",
      },
  }
---

# Ration card application status

## When to use

- "ration card ka status"
- "राशन कार्ड बना या नहीं"
- "Check the status of my ration card application"

## What you need

State and the application or reference number from the receipt or SMS. If the user lost it, ask for the applicant's name, mobile and date of application.

## Steps

1. Open https://nfsa.gov.in/ and go to the user's state food department portal; there is no common national status API.
2. Find the application status or track application page.
3. Enter the reference number; let the user type the captcha.
4. Read the status, the stage (verification, approved, rejected) and any remark.
5. If rejected or pending for long, explain the stated reason in plain words and suggest the block supply office or the portal grievance option.
6. If the page is down or changed, tell the user and give the nfsa.gov.in link to check.
7. If a captcha, OTP or login screen appears, stop and ask the user to enter it themselves. If the page is down, shows an error or no longer matches these steps, say so, do not guess, and send the user to the linked official page to check.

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
