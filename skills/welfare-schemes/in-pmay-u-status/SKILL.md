---
name: in-pmay-u-status
description: Check PMAY-U 2.0 application status by Aadhaar, mobile number or assessment ID (PMAY urban status check, track assessment status).
homepage: https://pmaymis.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🔍", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["salaried", "urban-poor"],
        "evidence": "https://newsonair.gov.in/over-1-25-crore-houses-sanctioned-under-pmay-urban-so-far-govt/",
        "checked": "2026-12-19",
      },
  }
---

# PMAY-Urban application status

## When to use

- "PMAY urban status check"
- "पीएमएवाई शहरी आवेदन की स्थिति"
- "Track my PMAY-U assessment status"

## What you need

The assessment ID, or the Aadhaar number, or the mobile number used in the application. The user types any captcha.

## Steps

1. Open https://pmaymis.gov.in/ in the OpenClaw browser and find the option to track assessment status.
2. Select the search method the user can use (assessment ID, Aadhaar or mobile) and enter it. Ask the user to type the captcha themselves, or send it in chat for this one use.
3. Read the status, stage and any remark the page shows.
4. If rejected or pending, read the remark and explain the plain meaning. Point to the urban local body or the lender for the next step.
5. If the page finds no record, say so and suggest checking the number or trying another search method.
6. If the portal is down, slow or the page looks different from these steps, do not guess: tell the user, give the official link and ask them to try later or check the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.


## Reply

Answer in the user's language, short, with the key fact first, then the next action.


## Sources

https://pmaymis.gov.in/
https://newsonair.gov.in/over-1-25-crore-houses-sanctioned-under-pmay-urban-so-far-govt/
