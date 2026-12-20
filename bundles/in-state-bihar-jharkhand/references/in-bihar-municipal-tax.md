---
name: in-bihar-municipal-tax
description: Look up and pay Bihar urban holding tax and water or sewer dues for an urban local body (holding tax, nagar nigam, Patna).
homepage: https://urban.bihar.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏙️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["households", "shopkeepers"],
        "evidence": "https://betastate.bihar.gov.in/righttoact.aspx",
        "checked": "2026-12-19",
      },
  }
---

# Bihar urban holding tax and water/sewer dues

## When to use

- "holding tax kaise bhare Patna"
- "Patna me holding tax kaise bharein?"

## What you need

City or nagar nigam, ward, holding number or owner name, and the user's own login if the portal asks.
If something is missing, ask for it before starting.

## Steps

1. Open https://urban.bihar.gov.in. The linked source did not respond in one check; if it fails say so and ask the user to retry later.
2. Find the property tax or holding tax option. Select city and ward and enter the holding number.
3. Read the dues: year, amount and any rebate or penalty shown. Show them as a short list.
4. Stop before payment: show the exact amount and holding details and wait for the user's yes. The user completes the payment themselves; you never enter a PIN.
5. Ask the user to save the receipt number. For wrong dues, tell them to go to the municipal office named on the portal.
6. If the page is down, times out or looks different from these steps, do not guess another address: say so, read what the page shows, and ask the user to try later or check the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or passwords, in memory or files; show only the last four digits back.
Keep only what the user asks you to remember, such as an application number.

## Reply

Answer in the user's language, short.
First line: the key fact (status, amount, due date or eligibility).
Then the next action. If you are unsure of a detail, say to check the official page linked below.

## Sources

https://urban.bihar.gov.in
