---
name: in-ceiling-price-check
description: Check a medicine against its NPPA ceiling price and MRP on Pharma Sahi Daam (dawai ceiling price, overcharging, NPPA, MRP, price complaint).
homepage: https://nppaipdms.gov.in/NPPA/PharmaSahiDaam/
metadata:
  {
    "openclaw": { "emoji": "💊", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "everyone"],
        "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2242917",
        "checked": "2026-12-19",
      },
  }
---

# Is this medicine overpriced?

## When to use

- "Chemist ne 120 liye, ceiling price kitna hai?"
- "kya ye dawai zyada mehngi bech rahe hain"
- "Check if this tablet is above the NPPA ceiling price"

## What you need

The medicine name with strength and form (for example 500 mg tablet), the pack size, the price the chemist charged, and a photo of the strip or bill if available.

## Steps

1. Open https://nppaipdms.gov.in/NPPA/PharmaSahiDaam/ in the OpenClaw browser. It is public and needs no login.
2. Search the medicine name. Pick the match with the same strength, form and pack size; ask the user if several match.
3. Read the ceiling price and MRP shown for that formulation.
4. Compare the price the user paid. Ceiling prices cover only scheduled formulations, so if the medicine is not listed, say it may not be price-controlled and show the MRP only.
5. Compare per unit if the pack size differs. Show the sum.
6. If the price is above the ceiling, tell the user they can complain through Pharma Jan Samadhan, which PIB says handles pricing complaints; link the PIB page and say to check it for the steps.
7. If a captcha appears, stop and ask the user to solve it in the browser window. If the page is down or does not load, say so, ask the user to try again later and do not guess. If the page layout has changed and a field named here is missing, tell the user and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep bills or the chemist's name unless the user wants to file a complaint.

## Reply

Reply in the user's language. First line: ceiling price, price paid, and whether it is above. Then the next action.

## Sources

https://nppaipdms.gov.in/NPPA/PharmaSahiDaam/
https://pib.gov.in/PressReleasePage.aspx?PRID=2242917
