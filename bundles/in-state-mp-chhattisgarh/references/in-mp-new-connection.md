---
name: in-mp-new-connection
description: Guide a new electricity connection or load change on the MP discom portal for homes and shops (naya bijli connection, load badhana, meter, discom)
homepage: https://mpcz.co.in/
metadata:
  {
    "openclaw": { "emoji": "💡", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["households", "shopkeepers"],
        "evidence": "https://mpcz.co.in/",
        "checked": "2026-12-19",
      },
  }
---

# MP new electricity connection or load change

## When to use

- "naya bijli connection"
- "load badhana hai"
- "How do I get a new electricity connection in MP?"

## What you need

The address, the connection type (home or shop), the load wanted, ID and address proof, and the user's login. Which discom serves the area is shown on the portal.

## Steps

1. Open https://mpcz.co.in/ in the OpenClaw browser. If the page shows a maintenance note or does not load, tell the user, do not guess, and suggest trying later or checking the linked official page.
2. Find the new connection or load change option. Page content was not confirmed when this skill was written; read the page and name what you see.
3. Read the documents list, charges and time limit shown there; do not give any figure from memory.
4. If a captcha or OTP appears, stop and ask the user to type it themselves, or to send it in chat for this one use.
5. After applying, read the application number and status.
6. If the page layout has changed and you cannot find the item, describe what you see and point the user to the linked official page; do not click unrelated buttons.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language (Hindi or English).
Say the documents needed or the status, then the next step.

## Sources

https://mpcz.co.in/
