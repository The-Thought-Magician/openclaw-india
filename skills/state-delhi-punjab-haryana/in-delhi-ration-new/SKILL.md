---
name: in-delhi-ration-new
description: Guide and help with a Delhi ration card on e-District: new priority household card, member add or delete, tracking (new ration card Delhi, PHH, AAY)
homepage: https://edistrict.delhigovt.nic.in
metadata:
  {
    "openclaw": { "requires": { "config": ["browser.enabled"] }, "emoji": "🍚" },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["low-income", "migrants", "women"],
        "evidence": "https://edistrict.delhigovt.nic.in/in/en/public/services.html",
        "checked": "2026-12-19",
      },
  }
---

# Delhi ration card on e-District

## When to use

- "new ration card Delhi apply"
- "Delhi ration card mein naam jodna hai"
- "Track my ration card application"

## What you need

What the user wants (new card, add or delete a member, transfer, or tracking), their mobile number for e-District login, and scanned documents the portal asks for. The user logs in themselves.

## Steps

1. Open https://edistrict.delhigovt.nic.in in the OpenClaw browser. Ask the user to log in themselves; they type the mobile number, password, OTP and captcha.
2. Go to the services list at https://edistrict.delhigovt.nic.in/in/en/public/services.html. The Food & Supply section names Priority Household Card issuance and member add, delete, transfer and split. Open the one that matches the request and read the documents and fields it asks for.
3. If the portal is down or times out, say so, do not retry in a loop, and suggest trying again later.
4. If the page layout or menu names differ from this skill, describe what you see, do not guess, and point the user to the official page in Sources.
5. Tell the user the document list shown on the service page before they start; do not use a list from memory. Help fill only the fields the user gives you.
6. For tracking, ask for the application number the user received and read the status on the portal.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep ID or document scans after the form is submitted.

## Reply

Reply in the user's language, short.
First line: the key fact (status, amount, due date or answer), then the next action.
If something could not be confirmed, say so and link the official page.

## Sources

https://edistrict.delhigovt.nic.in
https://edistrict.delhigovt.nic.in/in/en/public/services.html
