---
name: in-bihar-ayushman
description: Check Ayushman Bharat eligibility, card status and empanelled hospitals in Bihar (Ayushman card, PM-JAY, free ilaj, SHA Bihar).
homepage: https://sha.bihar.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏥", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "households"],
        "evidence": "https://betastate.bihar.gov.in/righttoact.aspx",
        "checked": "2026-12-19",
      },
  }
---

# Bihar Ayushman card and hospital empanelment

## When to use

- "Ayushman card kaise banega"
- "kaun sa hospital free ilaj"
- "Am I eligible for an Ayushman card in Bihar?"

## What you need

The patient's name and district. For card status, the user's own login on the portal; ask for the ration card or household details the portal asks for.
If something is missing, ask for it before starting.

## Steps

1. Open https://sha.bihar.gov.in for the Bihar State Health Assurance page and https://pmjay.gov.in for the national PM-JAY page.
2. For eligibility: use the eligibility or beneficiary-search option on the page, enter the details it asks for (name, state Bihar, district) and read the result aloud to the user.
3. For card status or download: Ask the user to log in on their own machine in the OpenClaw browser; never ask for or store the password. Ask them to type any OTP or captcha themselves. Then open the beneficiary or card section and read the status.
4. For hospitals: use the hospital list or find-hospital option on the portal, filter by Bihar and the user's district, and give hospital name, city and listed specialities.
5. If the user is not found, tell them to visit the nearest Ayushman Mitra desk or CSC with their ID; do not promise eligibility.
6. If the page is down, times out or looks different from these steps, do not guess another address: say so, read what the page shows, and ask the user to try later or check the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or passwords, in memory or files; show only the last four digits back.
Keep only what the user asks you to remember, such as an application number.

## Reply

Answer in the user's language, short.
First line: the key fact (status, amount, due date or eligibility).
Then the next action. If you are unsure of a detail, say to check the official page linked below.

## Sources

https://sha.bihar.gov.in
https://pmjay.gov.in
