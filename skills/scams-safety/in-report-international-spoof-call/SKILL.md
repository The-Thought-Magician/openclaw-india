---
name: in-report-international-spoof-call
description: Report an international call that shows an Indian +91 number to DoT through Sanchar Saathi (spoofed call, +91 fake number, Chakshu, DoT)
homepage: https://sancharsaathi.gov.in/sfc/
metadata:
  {
    "openclaw": { "emoji": "📞", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "scams-safety",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://www.sancharsaathi.gov.in/InternationalCall/ReportIntCall.jsp",
        "checked": "2026-12-19",
      },
  }
---

# Report an Indian-looking number that is an international call

## When to use

- "Ye call +91 se tha par foreign lag raha tha"
- "Report spoofed number to DoT"
- "Call showed an Indian number but was from abroad"

## What you need

The number that called, date and time, call details, a screenshot of the call log, and the user's mobile number for OTP.
The user's own browser with browser.enabled.

## Steps

1. Ask for the calling number, date and time, what the caller said and whether any money or details were lost. If money was lost, start with the `in-report-1930-guide` skill.
2. Open https://www.sancharsaathi.gov.in/InternationalCall/ReportIntCall.jsp in the OpenClaw browser. This form is for an international call that shows an Indian number. If the page is down or changed, tell the user and link it.
3. Fill the fields shown with the user's facts. Do not guess any dropdown; ask the user.
4. The portal asks for the user's mobile and an OTP. Ask the user to type the OTP and any captcha themselves, or send it in chat for this one use.
5. Show the whole filled form to the user and wait for the yes.
6. Submit, then read out any reference number shown.
7. For a suspected fraud call or message that is not spoofed, use Chakshu at https://sancharsaathi.gov.in/sfc/ on the same site. Say that ASTR takes no public input, so there is nothing for the user to do there.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the OTP or the user's mobile number after the report.
Never store full Aadhaar, PAN, bank account or card numbers, OTPs or PINs in memory or files; show only the last four digits back.

## Reply

First line: reported or not, with the reference number. Then tell the user to block the number.
Reply in the user's language (Hindi, Hinglish or English), short, with the key fact first, then the next action.

## Sources

https://www.sancharsaathi.gov.in/InternationalCall/ReportIntCall.jsp
https://sancharsaathi.gov.in/sfc/
