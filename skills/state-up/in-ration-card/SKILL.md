---
name: in-ration-card
description: Apply for a UP ration card, add or delete a family member, and check application status via e-District (ration card, naam jodna, NFSA).
homepage: https://fcs.up.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🍚", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["elders", "low-literacy", "rural", "women"],
        "evidence": "https://fcs.up.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Ration card application/correction

## When to use

- "ration card mein naam jodna hai"
- "राशन कार्ड का स्टेटस बताओ"
- "How do I apply for a new ration card in UP?"

## What you need

What the user wants: new card, add or delete a member, or status. For a change, the existing card number and the member's documents. For status, the application number.

## Steps

1. Open https://fcs.up.gov.in/. It links to e-District for applications and to a status tracker.
2. Follow the e-District link. Log in as the user, who enters the password or OTP themselves.
3. Pick the ration card service that matches the request: new card, member addition or deletion, or correction. Read the document list the page shows and tell the user which ones to prepare; do not invent a list.
4. Fill the fields from what the user gave. Show the full form back and follow the Approval section before submitting.
5. After submitting, read out the application number and tell the user to save it. For status, enter that number in the tracker and read the stage.
6. If a captcha appears, ask the user to type it; never solve it yourself.
7. If an OTP is needed, ask the user to type it or send it in chat for this one use.
8. If the site is down or looks different from these steps, say so, do not guess, and give the linked page so the user can retry later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in simple Hindi or the user's language. First line: what was done or the status. Then the next document or step.

## Sources

https://fcs.up.gov.in/
