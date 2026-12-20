---
name: in-cg-ration-status
description: Check Chhattisgarh ration card, monthly quota, e-KYC and new card steps on the food department portal (rashan card CG, PDS, e-KYC)
homepage: https://khadya.cg.nic.in/
metadata:
  {
    "openclaw": { "emoji": "🍚", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["households"],
        "evidence": "https://samagra.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Chhattisgarh ration card status

## When to use

- "rashan card CG status"
- "mera rashan card ka e-KYC ho gaya kya"
- "How do I apply for a new ration card in Chhattisgarh?"

## What you need

The ration card number or the family head's name, district and the application number if one exists. Ask for what is missing.

## Steps

1. Open https://khadya.cg.nic.in/ in the OpenClaw browser and find the ration card search, status or citizen services option.
2. Enter the ration card or application number as the page asks.
3. Read the card status, family members listed, e-KYC state and the monthly quota if shown.
4. For a new card or a change, read the page's own steps and list the documents it asks for; say to check the page for the current list.
5. If e-KYC is pending, tell the user to complete it at the place the portal names, such as the fair price shop.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser or send it in chat for this one use; never guess it.
7. If the page is down, slow or looks different from these steps, do not retry in a loop: tell the user, give the link, and suggest trying later or checking the linked official page.
8. Never invent a fee, deadline or helpline number; if the page does not show it, say to check the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or login details, in memory or files; show only the last four digits back.
Keep only what the user agrees to for a reminder.

## Reply

Answer in the user's language, short.
First line: the key fact (status, amount, date or result), then the next action.
Say when the answer comes from a page you could not open or read.

## Sources

https://khadya.cg.nic.in/
https://samagra.gov.in/
