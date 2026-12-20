---
name: in-pmkisan-beneficiary-list
description: Show whether a name is on the PM-Kisan village beneficiary list (gaon ki PM Kisan list, beneficiary list, village list).
homepage: https://pmkisan.gov.in/BeneficiaryStatus_New.aspx
metadata:
  {
    "openclaw": { "emoji": "👨‍🌾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["farmers"],
        "evidence": "https://pmkisan.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Village beneficiary list

## When to use

- "gaon ki PM Kisan list dikhao"
- "पीएम किसान की गांव की लिस्ट में मेरा नाम है?"
- "Show the PM-Kisan list for my village"

## What you need

The state, district, sub-district or block, and village, and the farmer's name. The user types the captcha.

## Steps

1. Open https://pmkisan.gov.in/BeneficiaryStatus_New.aspx in the OpenClaw browser and find the beneficiary list option in the page.
2. Pick state, district, sub-district or block and village from the drop-downs, matching the spelling on the page. Ask the user to type the captcha.
3. Open the list and look for the user's name. Report the matching row: name, father or husband name, and status, as shown.
4. If the name is not there, say it does not appear in that list; suggest the status page in the in-pmkisan-installment-status skill and, if still missing, the local agriculture office or CSC.
5. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves; never guess or bypass it.
6. If the portal is down, slow or the page looks different from these steps, do not guess: tell the user, give the official link and ask them to try later or check the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.


## Reply

Answer in the user's language, short, with the key fact first, then the next action.


## Sources

https://pmkisan.gov.in/BeneficiaryStatus_New.aspx
https://pmkisan.gov.in/
