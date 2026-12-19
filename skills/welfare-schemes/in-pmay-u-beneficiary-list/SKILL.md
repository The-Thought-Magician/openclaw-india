---
name: in-pmay-u-beneficiary-list
description: Search PMAY sanctioned beneficiary lists by state and city or village (PMAY list me naam, beneficiary list, PMAY-U, PMAY-G).
homepage: https://pmaymis.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📃", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["rural-poor", "urban-poor"],
        "evidence": "https://newsonair.gov.in/over-1-25-crore-houses-sanctioned-under-pmay-urban-so-far-govt/",
        "checked": "2026-12-19",
      },
  }
---

# PMAY beneficiary list search

## When to use

- "PMAY list me naam hai?"
- "पीएमएवाई लाभार्थी सूची में नाम देखो"
- "Is my name in the PMAY beneficiary list?"

## What you need

The name as in the Aadhaar, and the state, district and city or Panchayat. Say whether the house is urban or rural.

## Steps

1. For urban, open https://pmaymis.gov.in/ ; for rural, open https://pmayg.nic.in/ . Find the beneficiary list view on the page.
2. Select the state, district and city, or block and Panchayat, with the values the user gave. Let the user type any captcha themselves.
3. Search for the name, and for near spellings. Report each match with the name, father or husband name and sanction details shown.
4. If there is no match, say that the name does not appear in that list view, not that the application failed. Suggest checking the application status with the registration or assessment ID, or asking the municipal or Panchayat office.
5. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves; never guess or bypass it.
6. If the portal is down, slow or the page looks different from these steps, do not guess: tell the user, give the official link and ask them to try later or check the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.


## Reply

Answer in the user's language, short, with the key fact first, then the next action.


## Sources

https://pmaymis.gov.in/
https://pmayg.nic.in/
https://newsonair.gov.in/over-1-25-crore-houses-sanctioned-under-pmay-urban-so-far-govt/
