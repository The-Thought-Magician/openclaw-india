---
name: in-wb-duare-sarkar-service-followup
description: Track an application filed at a Duare Sarkar camp and explain delays (Duare Sarkar status, application follow up, WB scheme status).
homepage: https://ds.wb.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🔎",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "state-west-bengal-odisha",
      "access": "browser_login",
      "languages": [
        "bn",
        "hi",
        "en"
      ],
      "users": [
        "rural",
        "women"
      ],
      "evidence": "https://www.inkl.com/news/only-42-of-wb-s-daure-sarkar-beneficiaries-received-services-survey",
      "checked": "2026-12-19"
    }
  }
---

# Duare Sarkar application follow-up

## When to use

- "camp e dewa application er ki holo?"
- "Duare Sarkar me diya form ka status kya hai?"
- "My camp application is pending, what do I do?"

## What you need

The application ID or acknowledgement slip from the camp, and the scheme name.

## Steps

1. Open https://ds.wb.gov.in and find the status tracking page. If the site does not load or times out, do not retry in a loop; tell the user the portal is down and to try later.
2. Enter the application ID the user gave. If a captcha appears, ask the user to read it from the screen and type it in chat; never try to solve it yourself.
3. Read the status and any remark such as pending verification or rejected with a reason.
4. Explain in plain words what the status means. Do not guess a delivery date.
5. If the application is stuck or rejected, tell the user to take the acknowledgement slip to the BDO or municipality office, or file a grievance with the `in-wb-cm-grievance` skill.
6. A press survey said only 42 percent of beneficiaries received services; it is unverified, so do not repeat it as fact.
7. If the page layout has changed and a field or link is missing, stop, describe what you see, and point the user to the official page in Sources.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Show application and Aadhaar numbers back only as the last four digits.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or what is missing), then the next action. Say that portal details can change and that the official page is the final word.

## Sources

https://ds.wb.gov.in
https://www.inkl.com/news/only-42-of-wb-s-daure-sarkar-beneficiaries-received-services-survey
