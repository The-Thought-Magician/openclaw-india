---
name: in-track-ncrp-complaint
description: Check the status of a cyber crime complaint on NCRP with the acknowledgement number and mobile OTP (NCRP, track complaint, cybercrime.gov.in, ack number)
homepage: https://cybercrime.gov.in
metadata:
  {
    "openclaw": { "emoji": "🔎", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "scams-safety",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["victims"],
        "evidence": "https://cybercrime.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Track cybercrime complaint status

## When to use

- "Meri cyber complaint ka status batao"
- "Check status of ack no 31..."
- "NCRP complaint ka kya hua?"

## What you need

The acknowledgement number and the mobile number used for the complaint.
The user's own browser with browser.enabled. There is no public API.

## Steps

1. Ask for the acknowledgement number and the mobile number used when filing. If the user has neither, tell them to look at the SMS or email from the portal.
2. Open https://cybercrime.gov.in in the OpenClaw browser and choose 'Track Your Complaint'. If the page is down or changed, tell the user and link it.
3. Enter the acknowledgement number. The portal sends an OTP to the mobile; ask the user to type it and any captcha themselves, or send it in chat for this one use.
4. Read the status and any note, and give it as the portal says it. Do not add your own guess about the outcome.
5. If the status shows an FIR or the complaint is pending, explain only what the page states. For the police action, the user can contact the cyber cell; see `in-police-station-locator`.
6. If the user wants the money back, see `in-recover-money-refund-status`.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the OTP or the mobile number. Keep the acknowledgement number only if the user agrees.
Never store full Aadhaar, PAN, bank account or card numbers, OTPs or PINs in memory or files; show only the last four digits back.

## Reply

First line: the status in the portal's words. Then what it means and the next action.
Reply in the user's language (Hindi, Hinglish or English), short, with the key fact first, then the next action.

## Sources

https://cybercrime.gov.in
