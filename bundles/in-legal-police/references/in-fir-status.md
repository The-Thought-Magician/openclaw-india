---
name: in-fir-status
description: Find and download an FIR copy or check case status on a state police 'View FIR' page (FIR copy, FIR download, CCTNS, thana)
homepage: https://pib.gov.in/PressReleasePage.aspx?PRID=2238788
metadata:
  {
    "openclaw": {
      "emoji": "📄",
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
        "complainants",
        "claimants"
      ],
      "evidence": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2129715",
      "checked": "2026-12-19"
    }
  }
---

# FIR status and copy

## When to use

- "Meri FIR ki copy chahiye"
- "Download my FIR, number and police station I have"
- "FIR ka status kaise dekhen?"

## What you need

The state, district, police station, FIR number and year, or the complainant's name and date.
The user must be present to enter any OTP or captcha.

## Steps

1. Ask for the state, district, police station, FIR number, year and date. There is no national open API, so each state has its own citizen page.
2. Ask the user to open their state police website. Look for 'View FIR', 'FIR copy' or 'Citizen services'. Do not guess the address; if the user does not know it, say to search for their state police official site.
3. Open that page in the OpenClaw browser on the user's machine. Fill district, station, FIR number and year only after the user confirms them.
4. If a captcha or OTP appears, stop and ask the user to enter it. Never solve a captcha on their behalf.
5. Read the result: FIR number, date, sections, station. Tell the user that some states hide sensitive cases (for example sexual offences) from the public view.
6. If the portal is down, shows no record or has changed, say so. Suggest asking the station for a certified copy; the user is entitled to ask for one.
7. For insurance or court use, tell the user to check with the insurer or court whether a downloaded copy is accepted.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not save FIR text, victim names or contact numbers after the chat. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language. First line: found or not found, with the FIR number and station. Then sections and date, then the next action.

## Sources

https://pib.gov.in/PressReleasePage.aspx?PRID=2238788
