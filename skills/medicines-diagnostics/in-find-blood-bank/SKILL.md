---
name: in-find-blood-bank
description: Find blood banks near the user and check component stock on e-RaktKosh where updated (blood bank near me, A+ blood chahiye, rakt kosh, stock).
homepage: https://eraktkosh.mohfw.gov.in
metadata:
  {
    "openclaw": { "emoji": "🩸", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "browser_login",
        "languages": ["hi", "en", "ta", "bn"],
        "users": ["caregivers", "patients", "families"],
        "evidence": "https://www.newslaundry.com/2026/03/02/govt-claims-it-is-blood-sufficient-but-is-it",
        "checked": "2026-12-19",
      },
  }
---

# Find a blood bank and check stock

## When to use

- "blood bank near me"
- "A+ blood chahiye"
- "Chennai mein O negative platelets kahan milega?"

## What you need

Blood group, component (whole blood, packed cells, platelets, plasma), state and district or city. Ask the urgency.

## Steps

1. Open https://eraktkosh.mohfw.gov.in in the OpenClaw browser and go to the public blood bank search and stock page. No login is needed and there is no documented API.
2. Choose state, district and blood group and component as the page asks.
3. If a captcha appears, stop and ask the user to solve it in the browser window.
4. Read each bank: name, address, phone shown, component stock and last update time if shown.
5. Say that not all banks update stock, so a listed count may be old. Tell the user to phone the bank to confirm before travelling, using the number the portal shows.
6. If none shows stock, widen to nearby districts and suggest a blood camp or `in-blood-request`.
7. If the page is down or does not load, say so, ask the user to try again later and do not guess. If the page layout has changed and a field named here is missing, tell the user and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the patient's details after the task.

## Reply

Reply in the user's language. First line: nearest bank with stock and when updated. Then others, one per line, and "call to confirm".

## Sources

https://eraktkosh.mohfw.gov.in
https://www.newslaundry.com/2026/03/02/govt-claims-it-is-blood-sufficient-but-is-it
