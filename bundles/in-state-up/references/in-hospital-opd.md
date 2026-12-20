---
name: in-hospital-opd
description: Guide online OPD slip registration for UP government hospitals through ORS (OPD parcha, appointment, online registration, ORS, Aadhaar).
homepage: https://ors.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🏥", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["everyone", "rural", "urban"],
        "evidence": "https://ors.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Govt hospital OPD slip

## When to use

- "OPD ka parcha online"
- "How do I book an OPD slip online at a government hospital in UP?"

## What you need

The user's mobile number access (for OTP), the district and the hospital name, and the department they want.

## Steps

1. Open https://ors.gov.in/ in the OpenClaw browser and sign in as the user. If an OTP is asked, tell the user it goes to their registered mobile and ask them to type it themselves or send it in chat for this one use.
2. Choose the state Uttar Pradesh, the district and the hospital. If the hospital is not listed, tell the user it is not on ORS and they should check with the hospital.
3. Choose the department and an available date and slot, and fill in the patient's name and details as the user tells you.
4. Show the user the hospital, department, date and patient name before submitting.
5. After booking, read back the appointment reference or slip shown and tell the user to carry the slip and an ID to the hospital.
6. If a captcha appears, show it to the user and ask them to type it or send the answer; never try to bypass it.
7. If the page is down, slow or looks different from these steps, say so, do not guess field names, and ask the user to try later or to follow the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Do not keep health details or the patient's Aadhaar beyond this chat.

## Reply

Answer in the user's language, short, with the key fact first: hospital, department, date and slot first, then what to carry.

## Sources

https://ors.gov.in/
