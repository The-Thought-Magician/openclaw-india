---
name: in-pmay-g-status
description: Look up PMAY-G house sanction and instalments on AwaasSoft by registration number (PMAY gramin status, awas, AwaasPlus).
homepage: https://pmayg.nic.in/
metadata:
  {
    "openclaw": { "emoji": "🏠", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["rural-poor"],
        "evidence": "https://eparlib.sansad.in/bitstream/123456789/2994293/1/AU2547_oaIMWH.pdf",
        "checked": "2026-12-19",
      },
  }
---

# PMAY-G house sanction status

## When to use

- "PMAY gramin ka status"
- "मेरा आवास कब बनेगा"
- "Check my PMAY-G sanction and instalment"

## What you need

The PMAY-G registration number, or the state, district, block and village if the user does not know it. The page has a captcha and no API.

## Steps

1. Open https://pmayg.nic.in/ in the OpenClaw browser and find the AwaasSoft beneficiary search by registration number.
2. Enter the registration number the user gave. The captcha must be typed by the user; ask them to read it from the screen and send it in chat for this one use, or type it in the browser.
3. Read the sanction status, the sanction date and each instalment shown, with the amount and whether it is released.
4. If the number is not known, use the page's search by state, district, block and Panchayat if it exists, and let the user pick their name.
5. If the page shows no record, tell the user to ask the Gram Panchayat or block office whether the household is on the Awaas+ list.
6. If the portal is down, slow or the page looks different from these steps, do not guess: tell the user, give the official link and ask them to try later or check the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.


## Reply

Answer in the user's language, short, with the key fact first, then the next action.


## Sources

https://pmayg.nic.in/
https://eparlib.sansad.in/bitstream/123456789/2994293/1/AU2547_oaIMWH.pdf
