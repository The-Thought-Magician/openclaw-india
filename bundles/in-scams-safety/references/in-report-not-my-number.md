---
name: in-report-not-my-number
description: Mark SIM connections in your name as 'Not my number' on the DoT TAFCOP portal (TAFCOP, extra SIM, sanchar saathi, SIM in my name)
homepage: https://tafcop.sancharsaathi.gov.in
metadata:
  {
    "openclaw": { "emoji": "📵", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "scams-safety",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://tafcop.sancharsaathi.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Report a SIM that is not mine

## When to use

- "Ye SIM mera nahi hai, hatao"
- "Report extra SIM in my name"
- "Mere naam pe kitne SIM hain?"

## What you need

The user's own mobile number and the ability to receive an OTP. The user's own browser with browser.enabled.

## Steps

1. Open https://tafcop.sancharsaathi.gov.in in the OpenClaw browser. If the page is down or changed, tell the user and link it.
2. Enter the user's mobile number. The portal sends an OTP to that number; ask the user to type the OTP and any captcha themselves, or send it in chat for this one use.
3. Read the list of numbers connected in the user's name. Show them as last digits only and ask the user which are theirs.
4. For each number the user does not recognise, choose 'Not my number'. For a number they do not need, choose 'Not required'. Do not guess; the user decides each one.
5. Show the user exactly which numbers will be marked and with which option, then wait for yes.
6. Submit, then read out the ticket or reference ID shown.
7. Tell the user the report is checked by the telecom operator and the status can be tracked on the same portal.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the full list of numbers, the OTP or the user's Aadhaar details. Show numbers by last four digits only.
Never store full Aadhaar, PAN, bank account or card numbers, OTPs or PINs in memory or files; show only the last four digits back.

## Reply

First line: how many numbers were found and how many were reported. Then the reference ID and next action.
Reply in the user's language (Hindi, Hinglish or English), short, with the key fact first, then the next action.

## Sources

https://tafcop.sancharsaathi.gov.in
