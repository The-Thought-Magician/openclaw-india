---
name: in-state-cash-transfer-status
description: Check status of state cash schemes for women or farmers such as Ladki Bahin or Gruha Lakshmi on the state portal (ladki bahin, gruha lakshmi, paisa status).
homepage: https://pgportal.gov.in/
metadata:
  {
    "openclaw": { "emoji": "💸", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["mr", "hi", "kn"],
        "users": ["women"],
        "evidence": "https://pgportal.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# State cash transfer status

## When to use

- "Ladki Bahin ka paisa"
- "माझी लाडकी बहीण योजनेचा हप्ता आला का"
- "Gruha Lakshmi status check"

## What you need

The scheme name, state, application or beneficiary ID, and the registered mobile number.
The user does the OTP and captcha.

## Steps

1. Ask which state scheme and for the application ID.
2. Open the state's official scheme portal. Automated fetches of the Ladki Bahin site returned 403, so use the browser as the user would, not a script, and do not guess other URLs. Ask the user for the official link from their application SMS if unsure.
3. Find the application status or beneficiary status option and enter the ID; the user types the captcha and OTP.
4. Read the status: approved, pending, rejected, and payment instalments and dates if shown.
5. If rejected, read the reason and explain the usual fix, like Aadhaar seeding of the bank account; the state decides.
6. For a complaint, use the portal's grievance option or https://pgportal.gov.in/.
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

https://pgportal.gov.in/
